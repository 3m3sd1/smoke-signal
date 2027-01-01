// Tells the Smoke Signal Windows client what Claude Code is doing.
//
// Claude Code runs this for each hook event and passes the details on standard input. It never answers, never blocks
// Claude and always succeeds: if the client is closed, nothing happens. The client installs it, and Windows has all it
// needs to run. It is C# 5 so that the compiler included in Windows can build it.
//
//     claude-hook.exe <adapter port> <adapter token file>

using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Reflection;
using System.Text;
using System.Text.RegularExpressions;
using System.Threading;
using System.Web.Script.Serialization;
using Map = System.Collections.Generic.Dictionary<string, object>;

static class ClaudeHook
{
    // Windows takes about two seconds to refuse a closed local port. An open one answers at once.
    const int ConnectMilliseconds = 250;
    const int ActivitySeconds = 15;
    const int ClosedPauseSeconds = 20;
    // Tool events run beside Claude, so the last one can arrive just after the end.
    const int LateSeconds = 5;
    const int TextLimit = 400;
    const int StaleDays = 2;

    static readonly JavaScriptSerializer Json = new JavaScriptSerializer { MaxJsonLength = int.MaxValue, RecursionLimit = 1000 };
    static readonly UTF8Encoding Utf8 = new UTF8Encoding(false);

    static int port;
    static string token;
    static bool reachable = true;

    static int Main(string[] args)
    {
        try
        {
            string input = new StreamReader(Console.OpenStandardInput(), Utf8).ReadToEnd();
            // A tool result can hold any JSON, and this reader refuses an object with a "__type" it does not know.
            var details = (Map)Json.DeserializeObject(input.Replace("\"__type\"", "\"type\""));
            string session = Text(details, "session_id");
            if (!Regex.IsMatch(session, @"\A[A-Za-z0-9][A-Za-z0-9-]{0,63}\z")) return 0;
            port = int.Parse(args[0]);
            token = File.ReadAllText(args[1]).Trim();

            string folder = Path.Combine(Path.GetTempPath(), "smoke-signal-claude");
            Directory.CreateDirectory(folder);
            // Tools can finish together, so only one event at a time may change a chat's notes.
            using (FileStream file = OpenAlone(Path.Combine(folder, session)))
            {
                Map notes;
                try { notes = Json.DeserializeObject(new StreamReader(file, Utf8).ReadToEnd()) as Map ?? new Map(); }
                catch (ArgumentException) { notes = new Map(); }
                Handle(details, session, notes, Now());
                byte[] saved = Utf8.GetBytes(Json.Serialize(notes));
                file.SetLength(0);
                file.Write(saved, 0, saved.Length);
            }
            if (Text(details, "hook_event_name") == "SessionEnd") ForgetOldChats(folder);
        }
        catch (Exception) { }  // A display must never get in Claude's way.
        return 0;
    }

    // Send what one hook event means. The notes are what this chat remembers between events.
    static void Handle(Map details, string session, Map notes, double now)
    {
        string name = Text(details, "hook_event_name");
        string helper = Text(details, "agent_id");
        // One piece of work lasts from the user's message until Claude stops. The client cannot reopen a finished one.
        string work = Text(notes, "work");
        string waiting = Text(notes, "waiting");

        if (name == "UserPromptSubmit" && helper == null)
        {
            work = work ?? Begin(notes, session);
            notes.Remove("waiting");
            Send("started", work, null);
            string prompt = Regex.Replace(Text(details, "prompt") ?? "", "<system-reminder>.*?</system-reminder>", " ", RegexOptions.Singleline);
            // Reports from helpers and scheduled wake-ups arrive as prompts too, wrapped in a tag. They are not the user's words.
            if (!Regex.IsMatch(prompt, @"\A\s*<(?!pasted_content)[a-z][a-z-]*[ >]") && Excerpt(prompt) != null)
                Send("input", work, prompt);
        }
        else if (name == "PermissionRequest" || name == "PreToolUse" || name == "Notification")
        {
            // PreToolUse and Notification are set up only for questions and permission prompts.
            notes["waiting"] = helper ?? "main";
            Send("attention", work ?? Begin(notes, session), null);
        }
        else if (name == "PostToolUse" || name == "PostToolUseFailure")
        {
            if (work == null && now < Number(notes, "ended") + LateSeconds) return;
            if (waiting != null && waiting != (helper ?? "main")) return;  // Another helper is still waiting for the user.
            if (waiting == null && work != null && now < Number(notes, "next")) return;
            notes.Remove("waiting");
            work = work ?? Begin(notes, session);
            Send("started", work, null);
            Send("activity", work, "Claude used " + (Text(details, "tool_name") ?? "a tool"));
            notes["next"] = now + (reachable ? ActivitySeconds : ClosedPauseSeconds);
        }
        else if (name == "Stop" && helper == null && work != null)
        {
            string reply = Text(details, "last_assistant_message");
            if (HelpersRun(details))
            {
                notes.Remove("waiting");
                Send("started", work, null);
                if (Excerpt(reply) != null) Send("reply", work, reply);
                return;
            }
            Send("finished", work, reply);
            End(notes, now);
        }
        else if ((name == "Interrupt" || name == "StopFailure" || name == "SessionEnd") && helper == null)
        {
            if (work != null) Send("cancelled", work, null);
            End(notes, now);
        }
    }

    static string Begin(Map notes, string session)
    {
        string work = session + ":" + Guid.NewGuid().ToString("N");
        notes["work"] = work;
        return work;
    }

    static void End(Map notes, double now)
    {
        notes.Clear();
        notes["ended"] = now;
    }

    static bool HelpersRun(Map details)
    {
        object found;
        details.TryGetValue("background_tasks", out found);
        foreach (object item in found as object[] ?? new object[0])
        {
            var task = item as Map;
            string type = task == null ? null : Text(task, "type");
            if (type == "subagent" || type == "workflow" || type == "teammate") return true;
        }
        return false;
    }

    static void Send(string kind, string operation, string text)
    {
        if (!reachable) return;
        var item = new Map {
            { "version", 2 }, { "source", "claude-code" }, { "name", "Claude" }, { "logo", Logo() },
            { "event_id", Guid.NewGuid().ToString("N") }, { "kind", kind }, { "operation_id", operation },
            { "occurred_at", DateTime.UtcNow.ToString("yyyy-MM-dd'T'HH:mm:ss.ffffff'Z'", System.Globalization.CultureInfo.InvariantCulture) },
        };
        text = Excerpt(text);
        if (text != null) item["text"] = text;
        byte[] body = Utf8.GetBytes(Json.Serialize(item));
        byte[] head = Encoding.ASCII.GetBytes("POST /events HTTP/1.1\r\nHost: 127.0.0.1\r\nAuthorization: Bearer " + token +
            "\r\nContent-Type: application/json\r\nContent-Length: " + body.Length + "\r\nConnection: close\r\n\r\n");
        try
        {
            using (var client = new TcpClient(AddressFamily.InterNetwork))
            {
                IAsyncResult opening = client.BeginConnect(IPAddress.Loopback, port, null, null);
                if (!opening.AsyncWaitHandle.WaitOne(ConnectMilliseconds)) { reachable = false; return; }
                client.EndConnect(opening);
                client.SendTimeout = client.ReceiveTimeout = 1000;
                NetworkStream stream = client.GetStream();
                byte[] all = new byte[head.Length + body.Length];
                head.CopyTo(all, 0);
                body.CopyTo(all, head.Length);
                stream.Write(all, 0, all.Length);
                byte[] answer = new byte[256];
                while (stream.Read(answer, 0, answer.Length) > 0) { }
            }
        }
        catch (Exception) { reachable = false; }
    }

    static string Logo()
    {
        using (Stream picture = Assembly.GetExecutingAssembly().GetManifestResourceStream("logo.png"))
        using (var copy = new MemoryStream())
        {
            picture.CopyTo(copy);
            return Convert.ToBase64String(copy.ToArray());
        }
    }

    static string Excerpt(string text)
    {
        if (text == null) return null;
        text = Regex.Replace(text, "</?pasted_content[^>]*>", " ");
        // Half of a character pair is not valid text. The JSON reader can turn it into U+FFFD.
        text = Regex.Replace(text, @"[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?<![\uD800-\uDBFF])[\uDC00-\uDFFF]|\uFFFD", "");
        text = Regex.Replace(text, @"\s+", " ").Trim();
        if (text.Length > TextLimit) text = text.Substring(0, char.IsHighSurrogate(text[TextLimit - 1]) ? TextLimit - 1 : TextLimit);
        return text.Length == 0 ? null : text;
    }

    static FileStream OpenAlone(string path)
    {
        for (var clock = Stopwatch.StartNew(); ; Thread.Sleep(20))
        {
            try { return new FileStream(path, FileMode.OpenOrCreate, FileAccess.ReadWrite, FileShare.None); }
            catch (IOException) { if (clock.ElapsedMilliseconds > 2000) throw; }
        }
    }

    static void ForgetOldChats(string folder)
    {
        foreach (string path in Directory.GetFiles(folder))
        {
            try { if (File.GetLastWriteTimeUtc(path) < DateTime.UtcNow.AddDays(-StaleDays)) File.Delete(path); }
            catch (Exception) { }
        }
    }

    static double Now() { return (DateTime.UtcNow - new DateTime(1970, 1, 1, 0, 0, 0, DateTimeKind.Utc)).TotalSeconds; }

    static string Text(Map map, string key)
    {
        object value;
        return map.TryGetValue(key, out value) ? value as string : null;
    }

    static double Number(Map map, string key)
    {
        object value;
        return map.TryGetValue(key, out value) && value != null ? Convert.ToDouble(value) : 0;
    }
}

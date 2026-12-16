"""Fail if a malicious indicator appears live (not defanged) anywhere in the repo.

Two checks:
1. Every domain, URL, IP and email in iocs/*.csv (except rows marked legitimate
   or shared) must only appear in defanged form, for example hxxps://example[.]com.
   Detection rules are skipped: files in detections/ and yaml or yara code blocks
   need live values to work.
2. Every live http(s) link must point to an allowed host (sandboxes, VirusTotal,
   registries, cited research).
"""
import csv, glob, re, subprocess, sys

ALLOWED_HOSTS = {
    "app.any.run", "any.run", "www.virustotal.com", "tria.ge", "img.shields.io",
    "github.com", "rdap.org", "creativecommons.org", "www.stepsecurity.io",
    "www.air.security", "research.splunk.com",
}
TEXT = (".md", ".csv", ".yml", ".yaml", ".yar", ".txt", ".html")


def refang(value):
    return (value.replace("hxxps", "https").replace("hxxp", "http")
            .replace("[.]", ".").replace("[@]", "@"))


def indicators():
    found = set()
    for path in glob.glob("iocs/*.csv"):
        for row in csv.DictReader(open(path, encoding="utf-8")):
            if row["type"] not in ("domain", "url", "ip", "email"):
                continue
            if row["caution"].startswith(("legitimate", "shared")):
                continue
            live = refang(row["indicator"]).split("://")[-1].rstrip("/")
            if row["type"] in ("domain", "ip"):
                live = live.split(":")[0]
            found.add(live)  # a URL is checked with its full path
    return found


def main():
    files = [f for f in subprocess.run(["git", "ls-files"], capture_output=True,
             text=True).stdout.split() if f.endswith(TEXT) and not f.startswith(("iocs/", "detections/"))]
    problems = []
    iocs = indicators()
    for path in files:
        text = open(path, encoding="utf-8", errors="replace").read()
        rule_block = False
        for number, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("```"):
                rule_block = line.strip() in ("```yaml", "```yml", "```yara")
                continue
            if rule_block:
                continue
            hosts = re.findall(r"https?://([^/\s)`\"'<>|]+)", line)
            for host in hosts:
                if "." in host and host.lower() not in ALLOWED_HOSTS:
                    problems.append(f"{path}:{number}: live link to unlisted host {host}")
            line = re.sub(r"https?://(" + "|".join(map(re.escape, ALLOWED_HOSTS)) + r")/\S*", " ", line)
            for ioc in iocs:
                if re.search(r"(?<![\w.\[-])" + re.escape(ioc) + r"(?![\w-])", line, re.I):
                    problems.append(f"{path}:{number}: live indicator {ioc}")
    for problem in problems:
        print(problem)
    print(f"Checked {len(files)} files against {len(iocs)} indicators: {len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

import random
import time
import os
import sys

# ---------- Helpers ----------
def clear():
    os.system("clear" if os.name == "posix" else "cls")

def slow_print(text, delay=0.02):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print()

def hexstr(n=24):
    return ''.join(random.choice('abcdef0123456789') for _ in range(n))

# ---------- UI ----------
def banner():
    print("""
██╗   ██╗██╗   ██╗██╗     ███╗   ██╗███╗   ███╗██╗███╗   ██╗██████╗
██║   ██║██║   ██║██║     ████╗  ██║████╗ ████║██║████╗  ██║██╔══██╗
██║   ██║██║   ██║██║     ██╔██╗ ██║██╔████╔██║██║██╔██╗ ██║██║  ██║
╚██╗ ██╔╝██║   ██║██║     ██║╚██╗██║██║╚██╔╝██║██║██║╚██╗██║██║  ██║
 ╚████╔╝ ╚██████╔╝███████╗██║ ╚████║██║ ╚═╝ ██║██║██║ ╚████║██████╔╝
  ╚═══╝   ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝
            VulnMind :: CLI Analysis Engine
""")

# ---------- Data ----------
vulnerabilities = {
    "system": [
        ("Privilege Escalation Path", "رفع صلاحيات المستخدم إلى مستوى أعلى", "CRITICAL"),
        ("Service Misconfiguration", "تشغيل خدمات بإعدادات غير آمنة", "HIGH"),
        ("Insecure Boot Sequence", "التلاعب بعملية الإقلاع", "HIGH"),
        ("Weak Audit Logging", "عدم تسجيل الأحداث الحساسة", "MEDIUM"),
        ("Scheduler Timing Flaw", "التأثير على ترتيب تنفيذ العمليات", "LOW"),
    ],
    "application": [
        ("Authentication Logic Bypass", "تجاوز التحقق من تسجيل الدخول", "CRITICAL"),
        ("Session Fixation Vector", "تثبيت جلسة المستخدم والتحكم بها", "HIGH"),
        ("Improper Error Handling", "كشف معلومات داخلية عبر رسائل الخطأ", "MEDIUM"),
        ("Business Logic Abuse", "استغلال منطق التطبيق لنتائج غير مقصودة", "HIGH"),
        ("Rate Limit Absence", "إعادة الطلبات بدون قيود", "LOW"),
    ],
    "tool": [
        ("Unsafe Default Configuration", "إعدادات افتراضية قابلة للإساءة", "HIGH"),
        ("Command Flow Manipulation", "تغيير تسلسل تنفيذ الأوامر", "MEDIUM"),
        ("Plugin Trust Violation", "تحميل إضافات بدون تحقق", "HIGH"),
        ("Output Sanitization Failure", "مخرجات غير منقّاة تؤدي لتضليل", "LOW"),
        ("Update Channel Weakness", "التلاعب بآلية التحديث", "MEDIUM"),
    ]
}

# ---------- Core ----------
def scan_target(category):
    target_name = input(f"[+] Enter {category} name to scan: ").strip()
    if not target_name:
        print("[!] Target name required")
        return

    print(f"\n[*] Scanning {category.upper()} :: {target_name}\n")
    for i in range(1, 101):
        print(f"[{i}%] Inspecting segment :: {hexstr(28)}")
        time.sleep(0.02)

    found = random.sample(vulnerabilities[category], k=random.randint(1, 3))

    print("\n[✓] Analysis Completed\n")
    for idx, v in enumerate(found, 1):
        print(f"--- Finding #{idx} ---")
        print(f"Name   : {v[0]}")
        print(f"Impact : {v[1]}")
        print(f"Risk   : {v[2]}\n")

    choice = input("[?] Proceed to next phase? (yes/no): ").lower().strip()
    if choice == "yes":
        simulate_phase(target_name, found)
    else:
        print("[*] Findings stored for review\n")

def simulate_phase(target, findings):
    print(f"\n[*] Initializing next phase on {target}...\n")
    for i in range(1, 101):
        print(f"[{i}%] Phase execution :: {''.join(random.choice('ABCDEF0123456789') for _ in range(18))}")
        time.sleep(0.025)

    print("\n[✓] Phase completed")
    print("[i] Target behavior analyzed successfully\n")

# ---------- Loop ----------
def main():
    clear()
    banner()
    slow_print("Type a command to begin. (scan system | scan application | scan tool | exit)\n", 0.01)

    while True:
        try:
            cmd = input("VulnMind > ").strip().lower()

            if cmd == "scan system":
                scan_target("system")
            elif cmd == "scan application":
                scan_target("application")
            elif cmd == "scan tool":
                scan_target("tool")
            elif cmd == "exit":
                print("\n[!] Engine closed by user")
                sys.exit()
            else:
                print("Commands: scan system | scan application | scan tool | exit")

        except KeyboardInterrupt:
            print("\n\n[!] Interrupted by user")
            sys.exit()

# ---------- Run ----------
main()
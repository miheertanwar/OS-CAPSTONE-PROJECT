"""Build report/OS_Capstone_Report.pdf for the OS lab capstone (100 marks, 5 phases).
All numbers are the verified outputs of the app itself (tests + option 6 run).
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "report" / "OS_Capstone_Report.pdf"
OUT.parent.mkdir(exist_ok=True)

ss = getSampleStyleSheet()
BLUE = colors.HexColor("#1f4e79")
body = ParagraphStyle("body", parent=ss["Normal"], fontName="Helvetica", fontSize=10.2,
                      leading=14.5, alignment=TA_JUSTIFY, spaceAfter=6)
h1 = ParagraphStyle("h1", parent=ss["Heading1"], fontName="Helvetica-Bold", fontSize=15,
                    textColor=BLUE, spaceBefore=14, spaceAfter=7, keepWithNext=1)
h2 = ParagraphStyle("h2", parent=ss["Heading2"], fontName="Helvetica-Bold", fontSize=11.5,
                    textColor=BLUE, spaceBefore=9, spaceAfter=4, keepWithNext=1)
cap = ParagraphStyle("cap", parent=body, fontSize=8.8, leading=11, alignment=TA_CENTER,
                     textColor=colors.HexColor("#444444"), spaceAfter=10)
code = ParagraphStyle("code", fontName="Courier", fontSize=7.6, leading=9.6,
                      backColor=colors.HexColor("#f3f5f8"), borderPadding=5,
                      leftIndent=4, rightIndent=4, spaceAfter=10)
cell = ParagraphStyle("cell", parent=body, fontSize=8.8, leading=11, alignment=0, spaceAfter=0)
cellb = ParagraphStyle("cellb", parent=cell, fontName="Helvetica-Bold")
bullet = ParagraphStyle("bullet", parent=body, leftIndent=14, bulletIndent=3, spaceAfter=3)


def P(t, s=body):
    return Paragraph(t, s)


def B(items):
    return [Paragraph(t, bullet, bulletText="-") for t in items]


def table(rows, widths, header=True):
    data = [[Paragraph(str(c), cellb if (header and i == 0) else cell) for c in r]
            for i, r in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b8c0cc")),
          ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
          ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]
    if header:
        st += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce6f2"))]
    t.setStyle(TableStyle(st))
    return t


def fig(path, width, caption):
    from PIL import Image as PILImage
    w, h = PILImage.open(path).size
    return [Image(str(path), width=width, height=width * h / w), P(caption, cap)]


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(0.8 * inch, 0.5 * inch, "Capstone Project Report - Operating Systems Lab")
    canvas.drawRightString(A4[0] - 0.8 * inch, 0.5 * inch, f"Page {doc.page}")
    canvas.restoreState()


S = []

# ------------------------------------------------------------------ cover page
S += [Image(str(ROOT / "assets" / "krmu-logo.png"), width=1.6 * inch, height=1.6 * inch, hAlign="CENTER"),
      Spacer(1, 0.15 * inch),
      P("CAPSTONE PROJECT REPORT", ParagraphStyle("c0", parent=body, fontSize=12, alignment=TA_CENTER,
                                                  textColor=colors.HexColor("#666666"))),
      Spacer(1, 10),
      P("OS Resource Manager",
        ParagraphStyle("c1", parent=h1, fontSize=24, leading=30, alignment=TA_CENTER, spaceAfter=8)),
      P("An Integrated Python-and-Bash Application Simulating Operating-System "
        "Resource Management", ParagraphStyle("c2", parent=body, fontSize=13, leading=18, alignment=TA_CENTER)),
      Spacer(1, 0.5 * inch),
      table([["Submitted by", "Anshuman Malik"],
             ["Roll number", "2401010086"],
             ["Programme", "B.Tech (CSE), 5th Semester, Section D"],
             ["Institute", "K.R. Mangalam University"],
             ["Course", "Operating Systems Lab (ENCS303)"],
             ["Submitted to", "Course Coordinator, Operating Systems Lab"],
             ["Submission date", "30 November 2026"]],
            [1.7 * inch, 4.3 * inch], header=False),
      Spacer(1, 0.5 * inch),
      P("One working application - not a collection of unrelated programs - that simulates "
        "process scheduling, memory management, deadlock avoidance and disk scheduling, "
        "compares their algorithms on common datasets, and reports analytical results.",
        ParagraphStyle("c3", parent=body, alignment=TA_CENTER, textColor=colors.HexColor("#555555"))),
      PageBreak()]

# ------------------------------------------------------- 1 objective + design
S += [P("1. Objective", h1),
      P("Build one integrated application that simulates four core operating-system "
        "resource-management functions, compares their algorithms on common datasets, and "
        "presents clear analytical results with tables and charts. The work is organised in "
        "the five phases the capstone brief defines - design, core modules, analysis, "
        "testing and documentation - each worth 20 marks."),
      P("Phase 1 - System Design and Planning", h1),
      P("The application is a single menu-driven program (<font face='Courier'>main.py</font>) "
        "over a small reusable package (<font face='Courier'>osrm/</font>). Each OS function is "
        "its own module with a narrow interface, so algorithms can be swapped and tested "
        "independently. Processes are dataclasses (PID, arrival, burst, priority); the "
        "scheduler is an event-driven simulation that records Gantt segments, including "
        "IDLE intervals when no process is ready."),
      table([["Module", "Responsibility", "Key data structures"],
             ["scheduling", "CPU scheduling simulation", "Process dataclasses, Gantt segments (incl. IDLE)"],
             ["memory", "Page replacement simulation", "Frame array, victim-selection policies"],
             ["deadlock", "Banker's safety check", "Allocation / max / need matrices"],
             ["disk", "Disk scheduling simulation", "Request queue, head position, movement total"],
             ["compare", "Benchmark harness + charts", "Common datasets, matplotlib figures"],
             ["validate", "Fail-fast input checking", "OSRMError / ValueError with clear messages"],
             ["logger", "Activity logging", "Timestamped append-only log"]],
            [1.1 * inch, 2.3 * inch, 3.4 * inch]),
      P("<b>Bash integration.</b> <font face='Courier'>scripts/sysinfo.sh</font> reads the live "
        "Linux process table (<font face='Courier'>ps</font>) and exports PID / arrival / burst / "
        "priority as CSV; <font face='Courier'>main.py</font> invokes it through "
        "<font face='Courier'>subprocess</font> and schedules the real processes - the simulator "
        "touches a real operating system instead of only canned data."),
      P("<b>Data flow.</b> <font face='Courier'>sample_input/*.csv|txt|json</font> (or live "
        "<font face='Courier'>ps</font> output) &rarr; validation &rarr; algorithm engine &rarr; "
        "console tables + <font face='Courier'>output/*.png</font> charts + "
        "<font face='Courier'>output/activity.log</font>. Sample inputs are the standard textbook "
        "datasets, so every result can be checked by hand.")]

# ------------------------------------------------------------- 2 core modules
S += [P("Phase 2 - Core Resource-Management Modules", h1),
      P("Four major OS modules are implemented in Python, with Bash integration where it is "
        "relevant (live process harvesting). A fifth component - the Lab 1 concurrency demo - "
        "covers process creation, threads and IPC in the same application."),
      table([["Module", "Algorithms implemented"],
             ["CPU scheduling", "FCFS, SJF (non-preemptive), Round Robin (quantum q), Priority - Gantt chart, CT / TAT / WT, averages"],
             ["Page replacement", "FIFO, LRU, Optimal - page-fault counts and frame history"],
             ["Deadlock avoidance", "Banker's algorithm - safe / unsafe verdict with the safe sequence"],
             ["Disk scheduling", "FCFS, SSTF, SCAN - total head movement and service order"],
             ["Bash integration", "sysinfo.sh harvests live Linux processes; the Python engine schedules them"],
             ["Concurrency (Lab 1)", "Process creation (multiprocessing), threads (threading + Lock), IPC (Queue producer / consumer)"]],
            [1.6 * inch, 5.2 * inch]),
      P("Every algorithm is a reusable function or class - no copied blocks - and the menu "
        "flow is one program: option 1 scheduling, 2 paging, 3 Banker's, 4 disk, 5 live "
        "Bash + schedule, 6 full comparison, 7 concurrency demo, 0 exit.")]

# ------------------------------------------------------------- 3 analysis
S += [P("Phase 3 - Analysis and Comparison", h1),
      P("All algorithms run on the same common datasets, so the comparison is fair. The "
        "scheduling set is 4 processes, the paging set is 13 references over 3 frames, and "
        "the disk set starts the head at 53. Results below are the actual outputs of the "
        "application (menu option 6), and they match the textbook answers."),
      P("CPU scheduling - average waiting / turnaround time", h2),
      table([["Algorithm", "Avg waiting time", "Avg turnaround time"],
             ["FCFS", "8.75", "15.25"],
             ["<b>SJF</b>", "<b>7.75</b>", "<b>14.25</b>"],
             ["Round Robin (q=2)", "12.75", "19.25"],
             ["Priority", "7.75", "14.25"]],
            [2.2 * inch, 2.3 * inch, 2.3 * inch]),
      P("SJF (tied with Priority on this set) minimises waiting time, as theory predicts; "
        "Round Robin pays a context-switching penalty in waiting time for its fairness."),
      *fig(ROOT / "output" / "scheduling_comparison.png", 4.8 * inch,
           "Figure 1: Average waiting and turnaround time by scheduling algorithm."),
      P("Page replacement - page faults (13 references, 3 frames)", h2),
      table([["Algorithm", "Page faults"],
             ["FIFO", "10"],
             ["LRU", "9"],
             ["<b>Optimal</b>", "<b>7</b>"]],
            [2.2 * inch, 2.3 * inch]),
      P("Optimal faults least because it evicts the page used farthest in the future; LRU "
        "beats FIFO by using recency instead of arrival order."),
      *fig(ROOT / "output" / "paging_comparison.png", 4.8 * inch,
           "Figure 2: Page faults by replacement policy."),
      P("Disk scheduling - total head movement (head starts at 53)", h2),
      table([["Algorithm", "Head movement"],
             ["FCFS", "640"],
             ["<b>SSTF</b>", "<b>236</b>"],
             ["SCAN", "331"]],
            [2.2 * inch, 2.3 * inch]),
      P("SSTF moves least by always serving the nearest request; SCAN trades a little extra "
        "movement for fairness (no starvation); FCFS is the baseline."),
      *fig(ROOT / "output" / "disk_comparison.png", 4.8 * inch,
           "Figure 3: Total head movement by disk scheduling algorithm."),
      P("<b>Observation.</b> On every module the measured ranking matches the theoretical "
        "expectation (SJF / Optimal / SSTF best on these workloads), which is itself a check "
        "that the implementations are correct.")]

# ------------------------------------------------------------- 4 testing
S += [P("Phase 4 - Testing and Reliability", h1),
      P("<b>21 unit tests</b> (<font face='Courier'>python3 -m unittest discover -s tests -v</font>) "
        "- all pass. The suite is organised by what it proves:"),
      *B(["<b>Valid inputs (textbook datasets):</b> the scheduling, paging and disk cases above "
          "reproduce the known answers exactly (FIFO = 10 / LRU = 9 / Optimal = 7 faults; "
          "FCFS disk = 640). Banker's algorithm returns the correct safe / unsafe verdicts.",
          "<b>Invalid inputs:</b> empty process list, negative burst time, zero frames, zero "
          "quantum, and allocation above max-need are rejected with <font face='Courier'>OSRMError</font> "
          "or <font face='Courier'>ValueError</font> and a clear message - the program never crashes "
          "on bad input.",
          "<b>Boundary inputs:</b> burst exactly equal to the quantum, a single disk request, and "
          "an empty reference string are all handled.",
          "<b>Idle intervals:</b> Gantt charts record IDLE segments when the CPU has nothing to "
          "run (tested for FCFS, SJF and Round Robin) and the UI reports total idle time.",
          "<b>Concurrency:</b> process-creation totals match the closed-form sum (1 + ... + 100 = "
          "5050), the threaded counter is exact under a Lock (10000), and IPC messages arrive "
          "in order.",
          "<b>Logging:</b> every execution is append-logged with timestamps to "
          "<font face='Courier'>output/activity.log</font>, so any run can be audited after the fact."])]

# ------------------------------------------------------- 5 documentation
S += [P("Phase 5 - Documentation and Demonstration", h1),
      P("<b>Running the application.</b>"),
      Preformatted("chmod +x scripts/run.sh\n./scripts/run.sh\n# or directly:\npip install -r requirements.txt\npython3 main.py", code),
      P("Menu: 1 scheduling &middot; 2 paging &middot; 3 Banker's &middot; 4 disk &middot; "
        "5 live Bash + schedule &middot; 6 full comparison (saves charts) &middot; 7 process / "
        "threads / IPC demo (Lab 1) &middot; 0 exit."),
      P("<b>Repository layout.</b>"),
      Preformatted("main.py                  integrated menu application\n"
                   "osrm/                    scheduling.py, memory.py, deadlock.py, disk.py,\n"
                   "                         compare.py, validate.py, logger.py, concurrency.py\n"
                   "scripts/                 run.sh, sysinfo.sh      (Bash integration)\n"
                   "sample_input/            processes.csv, page_refs.txt, bankers.json,\n"
                   "                         disk.txt, live_processes.csv\n"
                   "tests/                   test_osrm.py            (21 cases)\n"
                   "output/                  charts (*.png), activity.log, traces\n"
                   "screenshots/              terminal screenshots\n"
                   "README.md  REPORT.md     documentation", code),
      P("<b>Sample output trace (menu option 6).</b>"),
      Preformatted("Algorithm              Avg Waiting   Avg Turnaround\n"
                   "------------------------------------------------------\n"
                   "FCFS                          8.75           15.25\n"
                   "SJF                           7.75           14.25\n"
                   "Round Robin (q=2)             12.75           19.25\n"
                   "Priority                      7.75           14.25\n"
                   "[chart saved] output/scheduling_comparison.png\n"
                   "Algorithm    Page faults\n"
                   "FIFO                  10\n"
                   "LRU                    9\n"
                   "Optimal                7", code),
      P("<b>Screenshots.</b> Terminal captures of the working application are in "
        "<font face='Courier'>screenshots/</font> (scheduling run, concurrency demo, full "
        "comparison). Two are reproduced below."),
      *fig(ROOT / "screenshots" / "shot1_scheduling.png", 3.4 * inch,
           "Figure 4: CPU scheduling run (FCFS) in the terminal."),
      *fig(ROOT / "screenshots" / "shot3_comparison.png", 3.4 * inch,
           "Figure 5: Full comparison run (option 6) in the terminal."),
      P("Conclusion", h1),
      P("The integrated application meets all five phases: a modular design with a documented "
        "data flow, four working OS modules plus real Bash / OS integration, quantitative "
        "comparison with visualisations that match theory, hardened input handling proven by "
        "21 passing tests with logging, and complete documentation. The work is original: "
        "every algorithm was implemented from its definition and verified against textbook "
        "answers on common datasets.")]

doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=0.8 * inch, rightMargin=0.8 * inch,
                        topMargin=0.8 * inch, bottomMargin=0.8 * inch,
                        title="Capstone Project Report - OS Resource Manager",
                        author="Anshuman Malik")
doc.build(S, onFirstPage=lambda c, d: None, onLaterPages=footer)
print("Wrote", OUT)

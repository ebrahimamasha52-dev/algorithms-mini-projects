from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle

doc = SimpleDocTemplate("insertion_sort_report.pdf", pagesize=letter,
                        leftMargin=0.7 * inch, rightMargin=0.7 * inch,
                        topMargin=0.55 * inch, bottomMargin=0.5 * inch,
                        title="Empirical Analysis of Insertion Sort")

title = ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=15, leading=19, spaceAfter=3)
sub = ParagraphStyle("s", fontName="Helvetica", fontSize=9, leading=11, textColor=colors.grey, spaceAfter=6)
h = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=10.5, spaceBefore=5, spaceAfter=2)
body = ParagraphStyle("b", fontName="Helvetica", fontSize=9, leading=11.8)

S = []
S.append(Paragraph("Empirical Analysis of Insertion Sort", title))
S.append(Paragraph("Algorithms: Analysis and Design - Mini Project", sub))

S.append(Paragraph("Problem", h))
S.append(Paragraph(
    "Insertion sort is known to be fast on small or nearly sorted inputs and slow on large random ones. "
    "This project checks that claim by measuring it: the number of comparisons and shifts, and the running time, "
    "for n = 100 to 5,000 on sorted, reverse-sorted and random inputs, and then compares it with merge sort.", body))

S.append(Paragraph("Method", h))
S.append(Paragraph(
    "Insertion sort was written in Python and instrumented to count comparisons (each evaluation of a[j] &gt; key) and shifts. "
    "Each input type was run for n = 100, 250, 500, 1000, 2000, 3000, 4000 and 5000. Time is the best of 3 runs using "
    "time.perf_counter. Random inputs are shuffled permutations with a fixed seed. Merge sort was timed on the same inputs. "
    "The reference curves c&middot;n and c&middot;n<super>2</super> are scaled to match the measured time at n = 5,000.", body))

S.append(Paragraph("Complexity analysis", h))
S.append(Paragraph(
    "Best case (sorted): the inner loop stops after one comparison, so there are n-1 comparisons and 0 shifts: &Omega;(n). "
    "Worst case (reversed): element i moves past all i earlier elements, giving n(n-1)/2 shifts: O(n<super>2</super>). "
    "Average case (random): about half of the earlier elements are larger, giving about n<super>2</super>/4 shifts: &Theta;(n<super>2</super>). "
    "The cost is driven by the number of shifts, because each shift is one unit of work and the comparisons are at most shifts + n - 1. "
    "Space is O(1) since the sort works in place.", body))

S.append(Paragraph("Experimental results", h))
data = [["n = 5,000", "Comparisons", "Shifts", "Insertion (ms)", "Merge (ms)"],
        ["Sorted", "4,999", "0", "0.43", "4.01"],
        ["Reversed", "12,497,500", "12,497,500", "827.2", "3.53"],
        ["Random", "6,254,286", "6,249,294", "393.6", "5.44"]]
t = Table(data, colWidths=[1.2 * inch, 1.5 * inch, 1.5 * inch, 1.4 * inch, 1.3 * inch])
t.setStyle(TableStyle([
    ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 8.5),
    ("FONT", (0, 1), (-1, -1), "Helvetica", 8.5),
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8edf5")),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
    ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
    ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
S.append(t)
S.append(Spacer(1, 4))
S.append(Image("insertion_vs_curves.png", width=7.0 * inch, height=7.0 * inch * 4 / 15))
S.append(Spacer(1, 3))
S.append(Paragraph(
    "The counts match the formulas: reversed gives exactly n(n-1)/2 = 12,497,500 shifts, random gives about n<super>2</super>/4 "
    "(6.25 million), and sorted gives n-1 comparisons. When n grows 5 times (1,000 to 5,000), the time on random input grows about 26 times "
    "(15.4 ms to 393.6 ms) and on reversed input about 29 times, close to the 25 times expected from n<super>2</super>. "
    "On sorted input it grows about 7 times, close to the linear 5 times. The measured curves follow c&middot;n on sorted input and "
    "c&middot;n<super>2</super> on reversed and random input.", body))

S.append(Paragraph("Comparison with merge sort", h))
S.append(Paragraph(
    "On sorted input insertion sort was about 9 times faster than merge sort at n = 5,000 (0.43 ms against 4.01 ms), because it does "
    "no shifts while merge sort always does n log n work. On random input merge sort was already faster at n = 100 in this test, and at "
    "n = 5,000 it was about 72 times faster (5.4 ms against 393.6 ms). On reversed input the gap was about 230 times. "
    "Sizes below 100 were not tested, so the exact crossover point on random data is not known from these results.", body))

S.append(Paragraph("Conclusion", h))
S.append(Paragraph(
    "The experiment supports the claim. Insertion sort is linear on sorted or nearly sorted data and quadratic on random or reversed data, "
    "and the number of shifts explains the running time. It is a good choice for small inputs, for data that is almost sorted, and when "
    "memory must stay O(1). For large random inputs merge sort, with its guaranteed O(n log n) time, is the better choice, at the cost of "
    "O(n) extra memory. Python timings are also affected by interpreter overhead, so the exact numbers will differ between machines, "
    "but the growth trends should be the same.", body))

doc.build(S)

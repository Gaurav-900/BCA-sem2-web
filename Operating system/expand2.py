import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

def replace_section(html, section_id, new_content):
    pattern = r'(<section class="topic-section" id="' + section_id + r'">)(.*?)(</section>)'
    replacement = r'\1\n' + new_content + r'\n\3'
    new_html = re.sub(pattern, replacement, html, flags=re.DOTALL)
    if html == new_html:
        print("Failed to replace " + section_id)
    return new_html

u2_scheduling = '''
      <h2 class="topic-title">2.1 CPU Scheduling — Detailed Concepts</h2>

      <div class="def-box">
        <div class="def-label">Definition</div>
        <strong>CPU Scheduling</strong> is the basis of multiprogrammed operating systems. By switching the CPU among processes, the OS can make the computer more productive. The objective is to have some process running at all times to maximize CPU utilization.
      </div>

      <h3>CPU-I/O Burst Cycle</h3>
      <p>Process execution consists of an alternating cycle of CPU execution and I/O wait. Processes alternate between these two states:</p>
      <ul>
        <li><strong>CPU Burst:</strong> Time spent computing.</li>
        <li><strong>I/O Burst:</strong> Time spent waiting for an I/O operation to complete.</li>
      </ul>
      <p>Processes can be classified as:</p>
      <div class="key-points">
        <div class="kp-item"><strong>I/O-Bound Process:</strong> Spends more time doing I/O than computations, many short CPU bursts.</div>
        <div class="kp-item"><strong>CPU-Bound Process:</strong> Spends more time doing computations, few very long CPU bursts.</div>
      </div>
      <p>An effective scheduling algorithm must balance these two types to keep both the CPU and I/O devices busy.</p>

      <h3>Types of CPU Schedulers</h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Scheduler Type</th><th>Also known as</th><th>Function</th><th>Frequency of execution</th></tr></thead>
          <tbody>
            <tr><td><strong>Long-term Scheduler</strong></td><td>Job Scheduler</td><td>Selects processes from the job pool and loads them into memory for execution. Controls the <em>degree of multiprogramming</em>.</td><td>Executes infrequently (seconds/minutes).</td></tr>
            <tr><td><strong>Short-term Scheduler</strong></td><td>CPU Scheduler</td><td>Selects from among the processes in the ready queue and allocates the CPU to one of them.</td><td>Executes very frequently (milliseconds). Must be highly efficient.</td></tr>
            <tr><td><strong>Medium-term Scheduler</strong></td><td>Swapper</td><td>Removes processes from memory (swaps out to disk) and later reinstates them (swaps in) to balance memory load.</td><td>Executes as needed to manage memory over-commitment.</td></tr>
          </tbody>
        </table>
      </div>

      <h3>Preemptive vs. Non-Preemptive Scheduling</h3>
      <p>CPU scheduling decisions may take place under four circumstances:</p>
      <ol>
        <li>When a process switches from running to waiting state (e.g., I/O request).</li>
        <li>When a process switches from running to ready state (e.g., an interrupt occurs).</li>
        <li>When a process switches from waiting to ready state (e.g., I/O completion).</li>
        <li>When a process terminates.</li>
      </ol>
      <p><strong>Non-Preemptive (Cooperative):</strong> Scheduling takes place only under circumstances 1 and 4. Once the CPU is given to a process, it holds the CPU until it releases it by terminating or switching to the waiting state. Eliminates race conditions but can cause starvation if a process hangs.</p>
      <p><strong>Preemptive:</strong> Scheduling can take place under all four circumstances. The OS can forcefully take the CPU away from a running process. Requires careful handling of shared data to avoid race conditions, but allows responsive interactive systems.</p>

      <h3>The Dispatcher</h3>
      <p>The <strong>Dispatcher</strong> is the module that gives control of the CPU to the process selected by the short-term scheduler. Its functions include:</p>
      <ul>
        <li>Switching context (saving the state of the old process and loading the state of the new one).</li>
        <li>Switching to user mode.</li>
        <li>Jumping to the proper location in the user program to restart it.</li>
      </ul>
      <p>The time it takes for the dispatcher to stop one process and start another is called the <strong>Dispatch Latency</strong>, which should be as fast as possible.</p>

      <h3>Scheduling Criteria</h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>Criterion</th><th>Description</th><th>Optimization Goal</th></tr></thead>
          <tbody>
            <tr><td>CPU Utilization</td><td>Percentage of time the CPU is actively executing instructions.</td><td>Maximize (Aim for 40% light load to 90% heavy load)</td></tr>
            <tr><td>Throughput</td><td>The number of processes completed per unit of time.</td><td>Maximize</td></tr>
            <tr><td>Turnaround Time</td><td>Total time from process submission to process completion. Includes waiting, executing, and I/O times.</td><td>Minimize</td></tr>
            <tr><td>Waiting Time</td><td>Total time a process spends waiting in the ready queue. The scheduler only affects this metric directly.</td><td>Minimize</td></tr>
            <tr><td>Response Time</td><td>Time from the submission of a request until the <em>first response</em> is produced (crucial for interactive systems).</td><td>Minimize</td></tr>
          </tbody>
        </table>
      </div>

      <div class="def-box" style="margin-top:1rem">
        <div class="def-label">Important Formulas for Numerical Problems</div>
        <code>Turnaround Time (TAT) = Completion Time − Arrival Time</code><br/>
        <code>Waiting Time (WT) = Turnaround Time − Burst Time</code><br/>
        <code>Response Time = First CPU Allocation Time - Arrival Time</code><br/>
        <code>Average Waiting Time = Sum of all Waiting Times / Total Number of Processes</code>
      </div>
'''

html = replace_section(html, 'u2-scheduling', u2_scheduling)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated u2-scheduling")

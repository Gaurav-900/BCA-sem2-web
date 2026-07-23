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

u1_types = '''
      <h2 class="topic-title">1.2 Types of Operating Systems</h2>

      <div class="collapsible" onclick="toggleCollapse(this)">
        <span>1. Simple Batch Systems</span><span class="coll-icon">+</span>
      </div>
      <div class="coll-body">
        <p><strong>Concept:</strong> The earliest computers were large, expensive, and lacked interactive terminals. Users prepared jobs on punch cards or magnetic tapes and handed them to a human operator. To speed up processing, the operator would batch together jobs with similar requirements. A special program called the <em>resident monitor</em> sequenced the execution of these batches.</p>
        <p><strong>Working Mechanism:</strong> Jobs were read into a magnetic tape, taken to the main computer, and executed one by one. The output was written to another tape and then printed. The user had absolutely no interaction with the job once it was submitted.</p>
        <div class="key-points">
          <div class="kp-item"><strong>Advantages:</strong> Reduces idle time between jobs by automating job sequencing. Shifts the burden of job transition from humans to the computer.</div>
          <div class="kp-item"><strong>Disadvantages:</strong> Poor CPU utilization because mechanical I/O devices were much slower than the electronic CPU. The CPU frequently remained idle waiting for I/O operations to complete. No interactive debugging.</div>
          <div class="kp-item"><strong>Examples:</strong> IBM 7090, IBM 360 early OS, FMS (FORTRAN Monitor System).</div>
        </div>
      </div>

      <div class="collapsible" onclick="toggleCollapse(this)">
        <span>2. Multiprogrammed Batch Systems</span><span class="coll-icon">+</span>
      </div>
      <div class="coll-body">
        <p><strong>Concept:</strong> Introduced to overcome the CPU idle time problem of Simple Batch Systems. The OS keeps multiple jobs (a subset of the total jobs in the job pool) in memory simultaneously. The CPU is multiplexed among them.</p>
        <p><strong>Working Mechanism:</strong> When a process needs to perform an I/O operation, the CPU does not sit idle; instead, the OS switches the CPU to another process in memory. When the I/O completes, the original process becomes ready again. This ensures that the CPU always has something to execute.</p>
        <div class="key-points">
          <div class="kp-item"><strong>Advantages:</strong> Significantly higher CPU and resource utilization. Increased system throughput.</div>
          <div class="kp-item"><strong>Disadvantages:</strong> Requires complex OS features like memory management (to allocate space for multiple jobs), CPU scheduling algorithms, and disk storage management. Still lacks user interactivity.</div>
          <div class="kp-item"><strong>Examples:</strong> IBM OS/360, early UNIX systems.</div>
        </div>
      </div>

      <div class="collapsible" onclick="toggleCollapse(this)">
        <span>3. Time-Sharing Systems (Multitasking)</span><span class="coll-icon">+</span>
      </div>
      <div class="coll-body">
        <p><strong>Concept:</strong> A logical extension of multiprogramming. Multiple users access the system simultaneously through terminals. The CPU is rapidly switched between user programs (every few milliseconds), creating the illusion that each user has a dedicated machine.</p>
        <p><strong>Working Mechanism:</strong> Uses CPU scheduling and multiprogramming to provide each user with a small portion of a time-shared computer. Programs are rapidly swapped in and out of memory to the disk.</p>
        <div class="key-points">
          <div class="kp-item"><strong>Advantages:</strong> Provides interactive computing. Quick response times. Reduces CPU idle time further while allowing multiple concurrent users.</div>
          <div class="kp-item"><strong>Disadvantages:</strong> Complex to implement. Requires advanced memory management (Virtual Memory) to handle jobs larger than physical RAM. Requires robust file systems and data protection due to multiple users.</div>
          <div class="kp-item"><strong>Examples:</strong> UNIX, MULTICS, Windows NT.</div>
        </div>
      </div>

      <div class="collapsible" onclick="toggleCollapse(this)">
        <span>4. Parallel Systems (Multiprocessor Systems)</span><span class="coll-icon">+</span>
      </div>
      <div class="coll-body">
        <p><strong>Concept:</strong> Systems possessing two or more processors in close communication, sharing the computer bus, clock, memory, and peripheral devices. Also known as <em>tightly coupled systems</em>.</p>
        <div class="key-points">
          <div class="kp-item"><strong>Symmetric Multiprocessing (SMP):</strong> Each processor runs an identical copy of the operating system. Processors communicate as peers. Most modern operating systems support SMP.</div>
          <div class="kp-item"><strong>Asymmetric Multiprocessing (AMP):</strong> One processor acts as the master, distributing tasks to slave processors. A boss-worker relationship.</div>
          <div class="kp-item"><strong>Advantages:</strong> Increased throughput (more work done in less time), economy of scale (cheaper than multiple single-processor systems as they share peripherals), and increased reliability (graceful degradation or fault tolerance).</div>
        </div>
      </div>

      <div class="collapsible" onclick="toggleCollapse(this)">
        <span>5. Distributed Systems</span><span class="coll-icon">+</span>
      </div>
      <div class="coll-body">
        <p><strong>Concept:</strong> A collection of physically separate, independent computers networked together to provide users with access to the various resources the system maintains. Also called <em>loosely coupled systems</em>.</p>
        <div class="key-points">
          <div class="kp-item"><strong>Working Mechanism:</strong> Processors do not share memory or a clock. They communicate via high-speed networks. To the user, a distributed OS appears as a single centralized OS.</div>
          <div class="kp-item"><strong>Advantages:</strong> Resource sharing (printers, databases), computation speedup (load sharing), extremely high reliability, and seamless communication.</div>
          <div class="kp-item"><strong>Disadvantages:</strong> Highly complex network setup, security vulnerabilities over networks, and dependence on network reliability.</div>
          <div class="kp-item"><strong>Examples:</strong> Cloud Computing backends, LOCUS, modern clustered environments.</div>
        </div>
      </div>

      <div class="collapsible" onclick="toggleCollapse(this)">
        <span>6. Real-Time Systems</span><span class="coll-icon">+</span>
      </div>
      <div class="coll-body">
        <p><strong>Concept:</strong> Used when there are rigid time requirements on the operation of a processor or the flow of data. Correctness depends not only on the logical result but on the time it is delivered.</p>
        <div class="key-points">
          <div class="kp-item"><strong>Hard Real-Time Systems:</strong> Guarantees that critical tasks complete on time. Missing a deadline results in total system failure (e.g., pacemakers, industrial control systems, weapon systems). These often lack virtual memory to avoid page fault delays.</div>
          <div class="kp-item"><strong>Soft Real-Time Systems:</strong> Critical real-time tasks get priority over others, but missing a deadline only degrades performance, it doesn't cause failure (e.g., streaming video, virtual reality, online transaction processing).</div>
          <div class="kp-item"><strong>Examples:</strong> VxWorks, QNX, RTLinux.</div>
        </div>
      </div>

      <h3>Comparison Summary of OS Types</h3>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Type</th><th>CPU Utilization</th><th>User Interaction</th><th>Key Characteristic</th><th>Example Use Case</th></tr>
          </thead>
          <tbody>
            <tr><td>Simple Batch</td><td>Very Low</td><td>None</td><td>No direct user access during execution</td><td>Legacy mainframe processing</td></tr>
            <tr><td>Multiprogrammed</td><td>High</td><td>None</td><td>Context switches on I/O wait</td><td>Large scale batch processing</td></tr>
            <tr><td>Time-Sharing</td><td>High</td><td>High / Interactive</td><td>Time-slicing / quantum-based allocation</td><td>Multi-user servers, modern desktops</td></tr>
            <tr><td>Parallel</td><td>Very High</td><td>Varies</td><td>Shared memory and bus across CPUs</td><td>High-performance computing (HPC)</td></tr>
            <tr><td>Distributed</td><td>Varies</td><td>Interactive</td><td>Independent nodes communicating via network</td><td>Cloud infrastructure, microservices</td></tr>
            <tr><td>Real-Time</td><td>Dedicated</td><td>Minimal</td><td>Strict deadline enforcement</td><td>Embedded systems, medical devices</td></tr>
          </tbody>
        </table>
      </div>
'''

html = replace_section(html, 'u1-types', u1_types)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated u1-types")

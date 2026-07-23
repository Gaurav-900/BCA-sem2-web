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

u1_services = '''
      <h2 class="topic-title">1.3 OS Services & System Calls</h2>

      <h3>Operating System Services</h3>
      <p>An operating system provides an environment for the execution of programs. It provides certain services to programs and to the users of those programs. These services are provided for the convenience of the programmer, to make the programming task easier.</p>
      
      <div class="table-wrap">
        <table>
          <thead><tr><th>Service</th><th>Description</th></tr></thead>
          <tbody>
            <tr><td><strong>User Interface</strong></td><td>Almost all operating systems have a user interface (UI). This can be a Command-Line Interface (CLI), a Batch Interface, or most commonly, a Graphical User Interface (GUI) with windows, pointers, and menus.</td></tr>
            <tr><td><strong>Program Execution</strong></td><td>The system must be able to load a program into memory and run that program. The program must be able to end its execution, either normally or abnormally (indicating error).</td></tr>
            <tr><td><strong>I/O Operations</strong></td><td>A running program may require I/O, which may involve a file or an I/O device. For specific devices, special functions may be desired. Users cannot directly control I/O devices; the OS must provide a means to do so.</td></tr>
            <tr><td><strong>File-System Manipulation</strong></td><td>Programs need to read and write files and directories. They also need to create and delete them by name, search for a given file, and list file information. Finally, some programs include permissions management to allow or deny access to files.</td></tr>
            <tr><td><strong>Communications</strong></td><td>There are many circumstances in which one process needs to exchange information with another process. Such communication may occur between processes that are executing on the same computer or between processes that are executing on different computer systems tied together by a computer network. Implemented via <em>Shared Memory</em> or <em>Message Passing</em>.</td></tr>
            <tr><td><strong>Error Detection</strong></td><td>The OS needs to be constantly aware of possible errors. Errors may occur in the CPU and memory hardware, in I/O devices, or in the user program. For each type of error, the OS should take the appropriate action to ensure correct and consistent computing.</td></tr>
            <tr><td><strong>Resource Allocation</strong></td><td>When multiple users or multiple jobs are running concurrently, resources must be allocated to each of them. Resources include CPU cycles, main memory, and file storage.</td></tr>
            <tr><td><strong>Accounting</strong></td><td>We want to keep track of which users use how much and what kinds of computer resources. This record keeping may be used for accounting (billing users) or simply for accumulating usage statistics.</td></tr>
            <tr><td><strong>Protection and Security</strong></td><td>Protection involves ensuring that all access to system resources is controlled. Security of the system from outsiders requires user authentication, defending external I/O devices from invalid access attempts, and recording all such connections for detection of break-ins.</td></tr>
          </tbody>
        </table>
      </div>

      <h3>System Calls</h3>
      <div class="def-box">
        <div class="def-label">Definition</div>
        <strong>System Calls</strong> provide the programmatic interface to the services made available by an operating system. They are generally written in C and C++, though some low-level tasks may need to be written in assembly-language instructions.
      </div>
      <p>System calls act as the bridge between user-space applications and the kernel. When a program needs a service from the OS (like reading a file or creating a process), it makes a system call. This triggers a hardware trap that shifts the CPU from user mode to kernel mode.</p>

      <h4>Categories of System Calls</h4>
      <div class="card-grid">
        <div class="func-card">
          <div class="func-icon">⚙</div>
          <div class="func-name">Process Control</div>
          <div class="func-desc">Used to create and manage processes. Examples: <code>fork()</code> (create new process), <code>exec()</code> (load program), <code>exit()</code> (terminate), <code>wait()</code> (wait for child process).</div>
        </div>
        <div class="func-card">
          <div class="func-icon">📄</div>
          <div class="func-name">File Management</div>
          <div class="func-desc">Used to manipulate files. Examples: <code>open()</code>, <code>read()</code>, <code>write()</code>, <code>close()</code>, <code>unlink()</code> (delete file).</div>
        </div>
        <div class="func-card">
          <div class="func-icon">🔌</div>
          <div class="func-name">Device Management</div>
          <div class="func-desc">Used to request and release devices, read, write, and reposition. Examples: <code>ioctl()</code>, <code>read()</code>, <code>write()</code> on device special files.</div>
        </div>
        <div class="func-card">
          <div class="func-icon">📊</div>
          <div class="func-name">Information Maintenance</div>
          <div class="func-desc">Used to transfer information between the user program and the operating system. Examples: <code>getpid()</code> (get process ID), <code>alarm()</code>, <code>sleep()</code>, <code>date/time</code> functions.</div>
        </div>
        <div class="func-card">
          <div class="func-icon">🌐</div>
          <div class="func-name">Communication</div>
          <div class="func-desc">Used for interprocess communication. Examples: <code>pipe()</code>, <code>socket()</code>, <code>send()</code>, <code>recv()</code>, <code>shmget()</code> (shared memory).</div>
        </div>
        <div class="func-card">
          <div class="func-icon">🔒</div>
          <div class="func-name">Protection</div>
          <div class="func-desc">Used to manage access control. Examples: <code>chmod()</code>, <code>chown()</code>.</div>
        </div>
      </div>

      <!-- Diagram: System Call Flow -->
      <h3>System Call Execution Flow (Dual-Mode Operation)</h3>
      <p>Modern processors support at least two modes of operation: <strong>User Mode</strong> and <strong>Kernel Mode</strong> (Supervisor/Privileged Mode). This dual-mode operation protects the OS from errant users.</p>
      <div class="diagram-wrap">
        <svg viewBox="0 0 620 200" xmlns="http://www.w3.org/2000/svg" class="diagram-svg">
          <rect x="20" y="20" width="160" height="60" rx="8" fill="#7c6bff" opacity="0.2" stroke="#7c6bff" stroke-width="1.5"/>
          <text x="100" y="47" text-anchor="middle" fill="#c5b9ff" font-family="Syne,sans-serif" font-size="13" font-weight="700">User Application</text>
          <text x="100" y="65" text-anchor="middle" fill="#9380ff" font-family="DM Mono,monospace" font-size="11">User Mode (Mode bit = 1)</text>

          <rect x="230" y="20" width="160" height="60" rx="8" fill="#f97316" opacity="0.2" stroke="#f97316" stroke-width="1.5"/>
          <text x="310" y="47" text-anchor="middle" fill="#fdba74" font-family="Syne,sans-serif" font-size="13" font-weight="700">System Call Invoked</text>
          <text x="310" y="65" text-anchor="middle" fill="#f97316" font-family="DM Mono,monospace" font-size="11">Software Trap (Interrupt)</text>

          <rect x="440" y="20" width="160" height="60" rx="8" fill="#22d3a5" opacity="0.15" stroke="#22d3a5" stroke-width="1.5"/>
          <text x="520" y="47" text-anchor="middle" fill="#6ee7d5" font-family="Syne,sans-serif" font-size="13" font-weight="700">OS Kernel Routine</text>
          <text x="520" y="65" text-anchor="middle" fill="#22d3a5" font-family="DM Mono,monospace" font-size="11">Kernel Mode (Mode bit = 0)</text>

          <!-- Arrows -->
          <line x1="180" y1="50" x2="228" y2="50" stroke="#888" stroke-width="2" marker-end="url(#arr)"/>
          <line x1="390" y1="50" x2="438" y2="50" stroke="#888" stroke-width="2" marker-end="url(#arr)"/>

          <!-- Return arrow -->
          <path d="M520,80 Q520,140 310,140 Q100,140 100,80" fill="none" stroke="#3f8cff" stroke-width="1.5" stroke-dasharray="5,3" marker-end="url(#arb)"/>
          <text x="310" y="158" text-anchor="middle" fill="#60a5fa" font-family="Syne,sans-serif" font-size="11">Restore Mode bit to 1 & Return to User Mode</text>
          <defs>
            <marker id="arb" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto">
              <path d="M8,0 L0,4 L8,8 Z" fill="#3f8cff"/>
            </marker>
          </defs>
        </svg>
        <div class="diagram-caption">Fig 1.2 — System Call Execution changing CPU Modes</div>
      </div>
      <p>When a system call is made, the hardware mode bit is flipped to 0 (Kernel Mode). The OS verifies the parameters, executes the privileged instruction, and then flips the mode bit back to 1 (User Mode) before returning control to the user application.</p>
'''

html = replace_section(html, 'u1-services', u1_services)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated u1-services")

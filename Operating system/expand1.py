import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

def replace_section(html, section_id, new_content):
    pattern = r'(<section class="topic-section" id="' + section_id + r'">)(.*?)(</section>)'
    # We want to keep the section tags and replace the content inside
    replacement = r'\1\n' + new_content + r'\n\3'
    # Use re.DOTALL to match across newlines
    new_html = re.sub(pattern, replacement, html, flags=re.DOTALL)
    return new_html

u1_intro = '''
      <h2 class="topic-title">1.1 What is an Operating System?</h2>

      <div class="def-box">
        <div class="def-label">Definition</div>
        An <strong>Operating System (OS)</strong> is a large and complex system software that acts as an intermediary between the computer user and the computer hardware. Its primary goal is to provide an environment in which a user can execute programs in a convenient and efficient manner.
      </div>

      <h3>Need for an Operating System</h3>
      <p>In the absence of an operating system, every user application would require its own logic to manage hardware components such as the CPU, memory, and I/O devices. This would result in an unmanageable duplication of effort and significant complexity for software developers.</p>
      <p>The OS solves this by providing a clean, abstract interface. It shields applications from the intricate details of hardware, handling low-level operations so that programs can focus solely on their intended functionality.</p>

      <h3>Primary Goals of an OS</h3>
      <ul>
        <li><strong>Convenience:</strong> Makes the computer easier to use by providing a user-friendly interface.</li>
        <li><strong>Efficiency:</strong> Allows computer system resources (CPU, memory, disks) to be used in an optimal manner.</li>
        <li><strong>Ability to Evolve:</strong> Permits effective development, testing, and introduction of new system functions without interfering with service.</li>
      </ul>

      <h3>Functions of an Operating System</h3>
      <div class="card-grid">
        <div class="func-card">
          <div class="func-icon">🖥</div>
          <div class="func-name">Process Management</div>
          <div class="func-desc">Handles process creation, execution, scheduling, suspension, and termination. It ensures fair allocation of the CPU among competing processes and handles synchronization and deadlocks.</div>
        </div>
        <div class="func-card">
          <div class="func-icon">💾</div>
          <div class="func-name">Memory Management</div>
          <div class="func-desc">Keeps track of memory usage (which parts are in use and by whom). Allocates and deallocates memory space as needed, maintaining memory maps and protection boundaries.</div>
        </div>
        <div class="func-card">
          <div class="func-icon">📁</div>
          <div class="func-name">File System Management</div>
          <div class="func-desc">Manages files and directories on storage devices. It provides operations to create, delete, read, write, and organize files, ensuring data persistence and integrity.</div>
        </div>
        <div class="func-card">
          <div class="func-icon">🔌</div>
          <div class="func-name">I/O Device Management</div>
          <div class="func-desc">Hides the peculiarities of hardware devices from the user. It manages device controllers, drivers, and buffering/caching for efficient I/O operations.</div>
        </div>
        <div class="func-card">
          <div class="func-icon">🔒</div>
          <div class="func-name">Security & Protection</div>
          <div class="func-desc">Enforces access control policies and protects system resources and user data from unauthorized access, malicious software, and unintentional errors.</div>
        </div>
        <div class="func-card">
          <div class="func-icon">🌐</div>
          <div class="func-name">Networking</div>
          <div class="func-desc">Facilitates communication between processes running on the same computer or across different computers in a distributed system, implementing various networking protocols.</div>
        </div>
      </div>

      <!-- Diagram: OS as Interface -->
      <h3>OS as a Layered Interface</h3>
      <p>The following diagram illustrates how the Operating System functions as an abstraction layer, separating user applications from the underlying physical hardware.</p>
      <div class="diagram-wrap">
        <svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" class="diagram-svg">
          <defs>
            <linearGradient id="g1" x1="0" y1="0" x2="1" y2="0">
              <stop offset="0%" stop-color="#7c6bff"/>
              <stop offset="100%" stop-color="#c26bff"/>
            </linearGradient>
          </defs>
          <!-- Layers -->
          <rect x="60" y="20" width="480" height="48" rx="10" fill="#7c6bff" opacity="0.15" stroke="#7c6bff" stroke-width="1.5"/>
          <text x="300" y="50" text-anchor="middle" fill="#c5b9ff" font-family="Syne,sans-serif" font-size="15" font-weight="700">USER APPLICATIONS (Compilers, Web Browsers)</text>

          <rect x="60" y="84" width="480" height="48" rx="10" fill="#3f8cff" opacity="0.15" stroke="#3f8cff" stroke-width="1.5"/>
          <text x="300" y="114" text-anchor="middle" fill="#93c5fd" font-family="Syne,sans-serif" font-size="15" font-weight="700">OPERATING SYSTEM (Kernel Interface & Services)</text>

          <rect x="60" y="148" width="480" height="48" rx="10" fill="#22d3a5" opacity="0.12" stroke="#22d3a5" stroke-width="1.5"/>
          <text x="300" y="178" text-anchor="middle" fill="#6ee7d5" font-family="Syne,sans-serif" font-size="15" font-weight="700">DEVICE DRIVERS & FIRMWARE</text>

          <rect x="60" y="212" width="480" height="48" rx="10" fill="#f97316" opacity="0.12" stroke="#f97316" stroke-width="1.5"/>
          <text x="300" y="242" text-anchor="middle" fill="#fdba74" font-family="Syne,sans-serif" font-size="15" font-weight="700">HARDWARE (CPU, RAM, Disk, I/O Devices)</text>

          <!-- Arrows -->
          <line x1="300" y1="68" x2="300" y2="84" stroke="#888" stroke-width="2" marker-end="url(#arr)"/>
          <line x1="300" y1="132" x2="300" y2="148" stroke="#888" stroke-width="2" marker-end="url(#arr)"/>
          <line x1="300" y1="196" x2="300" y2="212" stroke="#888" stroke-width="2" marker-end="url(#arr)"/>
          <defs>
            <marker id="arr" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto">
              <path d="M0,0 L8,4 L0,8 Z" fill="#888"/>
            </marker>
          </defs>
        </svg>
        <div class="diagram-caption">Fig 1.1 — Operating System as a resource manager and abstraction layer</div>
      </div>
'''

html = replace_section(html, 'u1-intro', u1_intro)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated u1-intro")

<h1 align="center">Git &amp; GitHub Homework — Simple Calculator</h1>

<p align="center">
  <b>Author:</b> <code>ismailin878-cmd</code> &nbsp;|&nbsp;
  <b>Main Branch:</b> <code>main</code> &nbsp;|&nbsp;
  <b>Secondary Branch:</b> <code>secondary</code> &nbsp;|&nbsp;
  <b>Language:</b> Python 3
</p>

<hr />

<h2>Project Description</h2>
<p>
  This repository was created for the <strong>Git &amp; GitHub Laboratory Assignment</strong>.
  It demonstrates multi-version tracking on the <code>main</code> branch, ignoring unwanted files
  using <code>.gitignore</code>, documenting a repository with HTML-enhanced Markdown in
  <code>README.md</code>, branching, and merging/reverting work from a secondary branch back to
  <code>main</code>.
</p>

<h2>Version History</h2>
<table>
  <thead>
    <tr>
      <th>Version</th>
      <th>Branch</th>
      <th>Summary of Changes</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>v1.0</code></td>
      <td><code>main</code></td>
      <td>Basic calculator supporting addition and subtraction</td>
    </tr>
    <tr>
      <td><code>v2.0</code></td>
      <td><code>main</code></td>
      <td>Added multiplication, division with zero-check, and operation menu</td>
    </tr>
    <tr>
      <td><code>v3.0</code></td>
      <td><code>main</code></td>
      <td>Added power (<code>^</code>), modulus (<code>%</code>), interactive loop, and history</td>
    </tr>
    <tr>
      <td><code>v4.0</code></td>
      <td><code>secondary</code> &rarr; <code>main</code></td>
      <td>Added <code>sqrt</code> (square root) operation on secondary branch and merged back into <code>main</code></td>
    </tr>
  </tbody>
</table>

<h2>Installation &amp; Usage</h2>
<pre><code>git clone https://github.com/ismailin878-cmd/git-homework.git
cd git-homework
python calculator.py</code></pre>

<details>
  <summary><strong>Files Included in Repository</strong></summary>
  <ul>
    <li><code>calculator.py</code> — Multi-version CLI calculator program</li>
    <li><code>.gitignore</code> — Excludes logs, caches, <code>.env</code>, IDE configs, and build folders</li>
    <li><code>README.md</code> — Project documentation formatted with HTML tags</li>
  </ul>
</details>

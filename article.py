"""CVE-2026-128040 research article. Edit the text here, then run: python build.py"""

ROUTE = "/findings/cve-2026-128040/"
TITLE = "CVE-2026-128040: Finding an Incomplete XSS Fix in OpenMage"
DESCRIPTION = ("Ramy Ardya describes how patch review and variant analysis uncovered an incomplete stored XSS "
               "fix in OpenMage's PayPal certificate configuration.")
SUBTITLE = ("How patch review and variant analysis revealed a stored XSS vulnerability in the PayPal "
            "certificate configuration.")
# Date the article goes live (not the CVE publication date).
PUBLISHED = ("2026-12-21", "21 December 2026")

BODY = """
<h2>Overview</h2>
<p>While reviewing previously disclosed vulnerabilities in OpenMage, I identified an incomplete fix for a stored cross-site scripting issue. The previous patch introduced output escaping for a certificate filename displayed on an administrative configuration page. However, the same value was still rendered without escaping in another part of the same method.</p>
<p>The vulnerability was confirmed in a local test environment and subsequently addressed by the maintainers. My report covered the PayPal certificate filename issue, one of four related issues consolidated under CVE-2026-128040.</p>

<section class="discovery">
<h2>How I found it</h2>

<h3>Reviewing historical security patches</h3>
<p>I approached OpenMage through its public vulnerability disclosure program. Rather than starting with a broad scan, I reviewed historical CVEs and security advisories, examining the associated patches to identify potential variants and incomplete fixes.</p>
<p>The underlying question was simple: had the patch eliminated the vulnerable behavior entirely, or only corrected the specific output location described in the original report?</p>

<h3>Identifying the patch gap</h3>
<p>I examined the fix for GHSA-gp6m-fq6h-cjcx, an earlier XSS advisory. The patch added escaping to the certificate filename when it was displayed as a visible label.</p>
<p>Within the same rendering method, the filename was also used to populate a hidden form input. Unlike the visible label, that second output had not been escaped.</p>
<p>The inconsistency was significant because the two locations received the same stored value but applied different output handling. Correctly escaping one occurrence did not resolve the risk associated with the other.</p>

<figure>
<div class="branch">
<p class="source">Stored certificate filename</p>
<ul>
<li class="protected"><strong>Visible filename label</strong><span>Escaped by prior fix</span><em>Protected</em></li>
<li class="vulnerable"><strong>Hidden form input</strong><span>Unescaped output</span><em>Remaining vulnerability</em></li>
</ul>
</div>
<figcaption>The earlier patch protected one rendering location while leaving another occurrence of the same value unescaped.</figcaption>
</figure>

<h3>Tracing the value through the application</h3>
<p>I examined the certificate upload and rendering flow to determine whether the filename could reach the remaining unescaped output. The filename was retained by the backend configuration model and subsequently reused when the administrative configuration page was rendered.</p>
<p>This established the connection between the input, its persistent storage, and the unprotected output context. The issue was therefore a candidate for stored XSS, rather than merely an isolated missing escaping call.</p>

<h3>Validating the hypothesis</h3>
<p>I reproduced the behavior in an authorized local OpenMage installation using two administrative roles: one restricted to the payment configuration and another with full administrative privileges.</p>
<p>The test confirmed that a value stored through the restricted role was rendered unsafely when the other administrator opened the configuration page.</p>
<p>The combination of static patch review and runtime validation was important: the first identified the potential vulnerability, while the second confirmed its actual behavior and cross-role security implications.</p>

<figure>
<ol class="steps">
<li>Historical advisories</li>
<li>Patch review / variant analysis</li>
<li>Identify inconsistent output escaping</li>
<li>Trace the stored value</li>
<li>Validate in an authorized local environment</li>
<li>Confirmed finding / responsible disclosure</li>
</ol>
<figcaption>Discovery methodology, from historical patch review to validated vulnerability report.</figcaption>
</figure>
</section>

<h2>Root cause</h2>
<p>The issue occurred in the certificate filename rendering logic within <code>Mage_Adminhtml_Block_System_Config_Form_Field_File</code>, in its <code>_getDeleteCheckbox()</code> method.</p>
<p>The existing patch escaped the string used in the visible filename label. A second reference to the same value, used for the hidden input, did not apply equivalent protection.</p>
<p>The backend retained the filename as supplied, allowing untrusted content to reach the HTML output. This was an incomplete remediation of the earlier XSS issue.</p>

<h2>Security impact</h2>
<p>The issue required an authenticated administrator with access to the affected payment configuration, as well as another administrator visiting the affected page.</p>
<p>A restricted administrative user could therefore introduce persistent content that executed in another administrator's browser context, potentially allowing actions beyond the restricted user's own privileges.</p>
<p>The finding was not an unauthenticated attack, and it did not demonstrate direct access to the HttpOnly session cookie. The security concern was the execution of untrusted script within the context of a more privileged administrative session.</p>

<h2>Remediation</h2>
<p>The maintainers updated the affected rendering logic to escape the value in the previously unprotected hidden input, in addition to the visible filename label.</p>
<p>Affected users should upgrade to the relevant fixed OpenMage release.</p>
<table>
<thead><tr><th scope="col">Affected versions</th><th scope="col">Fixed versions</th></tr></thead>
<tbody>
<tr><td>Before 20.18.2</td><td>20.18.2, 20.19.0</td></tr>
<tr><td>21.0.0-beta1 to before 21.0.0-beta3</td><td>21.0.0-beta3</td></tr>
</tbody>
</table>
<p>The broader lesson from this finding is that a security patch should account for all relevant uses of the affected value. Fixing one output location does not necessarily eliminate the underlying vulnerability across adjacent rendering contexts.</p>

<h2>Disclosure timeline</h2>
<table>
<thead><tr><th scope="col">Date (2026)</th><th scope="col">Event</th></tr></thead>
<tbody>
<tr><td><time datetime="2026-05-14">14 May</time></td><td>GitHub advisory draft created for my report</td></tr>
<tr><td><time datetime="2026-09-04">4 September</time></td><td>Fix committed</td></tr>
<tr><td><time datetime="2026-10-26">26 October</time></td><td>Report consolidated into the published advisory</td></tr>
<tr><td><time datetime="2026-11-13">13 November</time></td><td>CVE-2026-128040 published</td></tr>
</tbody>
</table>

<h2>Scope and credits</h2>
<p>My individual contribution was the discovery and reporting of the PayPal certificate filename stored XSS issue. The published CVE consolidates this issue with three additional stored XSS findings reported by Tenzai.</p>
<p>The CVSS scores shown above apply to the combined CVE; they should not be interpreted as an independent severity assessment of my individual finding.</p>
<p>Fix by colinmollenhour; review by Hanmac.</p>

<h2>References</h2>
<ul class="refs">
<li><a href="https://www.cve.org/CVERecord?id=CVE-2026-128040">CVE-2026-128040 — CVE record</a></li>
<li><a href="https://github.com/OpenMage/magento-lts/security/advisories/GHSA-m858-x59w-rmp5">GHSA-m858-x59w-rmp5 — published OpenMage security advisory</a></li>
<li><a href="https://osv.dev/vulnerability/CVE-2026-128040">CVE-2026-128040 — OSV record</a></li>
<li>Earlier advisory: <a href="https://github.com/OpenMage/magento-lts/security/advisories/GHSA-gp6m-fq6h-cjcx">GHSA-gp6m-fq6h-cjcx</a></li>
<li>Fix commit: <a href="https://github.com/OpenMage/magento-lts/commit/e97e257b8f8d74d2e52dbf28caa211c262ff26be">e97e257b8f</a></li>
</ul>
"""

FACTS = [
    ("Project", "OpenMage (magento-lts)"),
    ("Vulnerability type", "Stored Cross-Site Scripting (XSS)"),
    ("Classification", "CWE-79"),
    ("CVE", "CVE-2026-128040"),
    ("CVSS v4.0", "8.4 — High (combined CVE)"),
    ("CVSS v3.1", "6.1 — Medium (combined CVE)"),
    ("Disclosure", "Public"),
]

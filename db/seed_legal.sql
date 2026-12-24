CREATE TABLE IF NOT EXISTS legal_documents (
    doc_key TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    version TEXT NOT NULL,
    body_html TEXT NOT NULL,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

INSERT INTO legal_documents (doc_key, title, version, body_html)
VALUES
    ('privacy', 'Nebra Privacy Policy', '2026-12-24', '<h3>NEBRA</h3>
<h4>PRIVACY POLICY</h4>
<p>Effective Date: 24 December 2026</p>
<p>Last Updated: 24 December 2026</p>
<h4>1. Introduction</h4>
<p>Nebra values the privacy and security of its users.</p>
<p>This Privacy Policy explains how Nebra collects, processes, stores, uses, shares and protects personal information when users access or use its artificial intelligence platform.</p>
<p>This policy applies to Nebra&#x27;s website, applications, account services and AI-powered features.</p>
<p>By using Nebra, you acknowledge that you have read this Privacy Policy.</p>
<h4>2. Information We Collect</h4>
<p>Nebra may collect different categories of information depending on how users interact with the platform.</p>
<p><strong>2.1 Account Information</strong></p>
<p>When creating an account, users may provide:</p>
<ul>
<li>Full name.</li>
<li>Email address.</li>
<li>Phone number.</li>
<li>Password credentials.</li>
<li>Profile picture.</li>
<li>Other profile information voluntarily provided.</li>
</ul>
<p>Passwords should be stored using secure password-hashing methods rather than as readable text.</p>
<p><strong>2.2 Conversations and User Submissions</strong></p>
<p>When using Nebra&#x27;s AI services, users may submit:</p>
<ul>
<li>Text messages and questions.</li>
<li>Images and photographs.</li>
<li>Documents and other uploaded files.</li>
<li>Audio recordings or voice messages, where supported.</li>
<li>Other information submitted through platform features.</li>
</ul>
<p>Such information may be processed to generate AI responses and provide requested services.</p>
<p><strong>2.3 Technical and Usage Information</strong></p>
<p>Nebra may collect technical information such as:</p>
<ul>
<li>Device type.</li>
<li>Operating system.</li>
<li>Browser information.</li>
<li>IP address.</li>
<li>Login records.</li>
<li>Usage activity.</li>
<li>Error reports.</li>
<li>Security and diagnostic information.</li>
</ul>
<p>This information helps maintain platform performance, security and reliability.</p>
<h4>3. How We Use Information</h4>
<p>Nebra may use collected information for the following purposes:</p>
<ul>
<li>Creating and managing user accounts.</li>
<li>Authenticating users during login.</li>
<li>Providing AI-powered conversations and responses.</li>
<li>Processing uploaded images, documents and other content.</li>
<li>Maintaining conversation history where supported.</li>
<li>Improving platform functionality and reliability.</li>
<li>Detecting fraudulent, abusive or unauthorized activities.</li>
<li>Providing customer support.</li>
<li>Managing subscriptions and payments where applicable.</li>
<li>Meeting legal and regulatory obligations.</li>
</ul>
<p>Nebra will not use personal information for purposes incompatible with the purposes described in this policy without an appropriate legal basis.</p>
<h4>4. Artificial Intelligence and Conversation Data</h4>
<p>Nebra uses artificial intelligence technologies to process user messages and generate responses.</p>
<p>When users interact with Nebra, their submitted information may be processed by Nebra&#x27;s infrastructure and, where applicable, authorized third-party AI service providers.</p>
<p>Depending on the features and settings available, conversation information may be stored to provide chat history, maintain account functionality, investigate technical issues or protect the platform.</p>
<p>Users should avoid submitting passwords, financial account credentials, highly sensitive personal information or other confidential information unless a feature specifically requires it and appropriate safeguards are provided.</p>
<p>Nebra does not guarantee that AI-generated responses are accurate or suitable for every purpose.</p>
<h4>5. Data Storage and Security</h4>
<p>Nebra takes reasonable technical and organizational measures to protect personal information against:</p>
<ul>
<li>Unauthorized access.</li>
<li>Loss or destruction.</li>
<li>Unauthorized disclosure.</li>
<li>Alteration.</li>
<li>Misuse.</li>
</ul>
<p>Security measures may include encryption, access controls, authentication mechanisms, secure infrastructure and monitoring.</p>
<p>However, no internet-based system can guarantee absolute security.</p>
<p>Users are responsible for protecting their passwords and keeping their login credentials confidential.</p>
<h4>6. Sharing of Information</h4>
<p>Nebra does not sell users&#x27; personal information to third parties.</p>
<p>Information may be shared where necessary with:</p>
<ul>
<li>Authorized hosting and cloud infrastructure providers.</li>
<li>AI technology providers involved in delivering services.</li>
<li>Payment processors where payments are supported.</li>
<li>Security and technical service providers.</li>
<li>Professional advisers where necessary.</li>
<li>Government authorities or law enforcement where legally required.</li>
</ul>
<p>Third-party service providers are expected to process information only for authorized purposes and subject to applicable contractual and legal safeguards.</p>
<h4>7. Data Retention</h4>
<p>Nebra retains personal information only for as long as reasonably necessary to provide its services, fulfill legitimate operational purposes, comply with legal obligations and resolve disputes.</p>
<p>Conversation history and uploaded content may remain stored according to the applicable account settings and retention arrangements.</p>
<p>When information is no longer required, Nebra will take appropriate steps to delete or securely dispose of it, subject to applicable legal requirements and legitimate retention needs.</p>
<h4>8. User Rights and Data Control</h4>
<p>Subject to applicable laws, users may have the right to:</p>
<ul>
<li>Request access to their personal information.</li>
<li>Request correction of inaccurate information.</li>
<li>Request deletion of personal information.</li>
<li>Request information about how their data is processed.</li>
<li>Object to certain forms of processing.</li>
<li>Request restriction of certain processing activities.</li>
<li>Withdraw consent where processing is based on consent.</li>
</ul>
<p>Users may also request account closure or deletion through available platform settings or official support channels.</p>
<p>Some information may need to be retained where required by law or necessary for legitimate security and legal purposes.</p>
<h4>9. Cookies and Similar Technologies</h4>
<p>Where Nebra uses cookies or similar technologies, they may be used to:</p>
<ul>
<li>Maintain login sessions.</li>
<li>Remember user preferences.</li>
<li>Improve website functionality.</li>
<li>Monitor platform performance.</li>
<li>Protect against unauthorized access.</li>
</ul>
<p>Users may manage certain cookie preferences through their browser or available platform settings.</p>
<h4>10. Children&#x27;s Privacy</h4>
<p>Nebra is not intended for children below the minimum age permitted by applicable law.</p>
<p>Users who are below the applicable minimum age must not create accounts or use the platform without any legally required parental or guardian authorization.</p>
<p>Nebra does not knowingly seek to collect personal information from children in violation of applicable laws.</p>
<p>If such information is identified, appropriate steps will be taken to address it.</p>
<h4>11. International Data Transfers</h4>
<p>Nebra may use infrastructure and service providers located in different countries.</p>
<p>As a result, personal information may be transferred or processed outside the country where the user resides.</p>
<p>Where such transfers occur, Nebra will take appropriate steps to ensure that the information receives protection consistent with applicable data protection laws.</p>
<h4>12. Changes to This Privacy Policy</h4>
<p>Nebra may update this Privacy Policy to reflect changes in its services, technology, data practices or legal obligations.</p>
<p>Significant changes will be communicated through appropriate platform notifications or other available communication channels.</p>
<p>Users are encouraged to review this policy periodically.</p>
<h4>13. Contact and Privacy Requests</h4>
<p>For questions, complaints or requests relating to personal information and privacy, users may contact:</p>
<p>Platform: Nebra</p>
<p>Privacy Contact: [Insert Official Privacy Email]</p>
<p>Support Email: [Insert Official Support Email]</p>
<p>Website: [Insert Official Website]</p>
<p>Operator/Company: [Insert Legal Company Name]</p>
<h4>14. Applicable Law</h4>
<p>This Privacy Policy shall be interpreted in accordance with applicable data protection and privacy laws, including the applicable laws of Uganda.</p>
<p>Where relevant, Nebra will comply with applicable requirements concerning personal data processing, data subject rights, security and international data transfers.</p>
<hr>
<p>End of Privacy Policy</p>
<p>© Nebra. All rights reserved.</p>'),
    ('terms', 'Nebra Terms and Conditions', '2026-12-24', '<h3>NEBRA</h3>
<h4>TERMS AND CONDITIONS</h4>
<p>Effective Date: 24 December 2026</p>
<p>Last Updated: 24 December 2026</p>
<h4>1. Introduction</h4>
<p>Welcome to Nebra.</p>
<p>Nebra is an artificial intelligence (AI) platform designed to provide users with conversational assistance, information, content generation and other AI-powered services.</p>
<p>These Terms and Conditions govern your access to and use of the Nebra platform, including its website, applications, features and services.</p>
<p>By creating an account, accessing or using Nebra, you acknowledge that you have read, understood and agreed to these Terms and Conditions.</p>
<p>If you do not agree with these Terms, you must not use the platform.</p>
<h4>2. Eligibility and Account Registration</h4>
<p>To access certain Nebra services, users may be required to create an account.</p>
<p>During registration, users may be asked to provide information including:</p>
<ul>
<li>Full name.</li>
<li>Email address or phone number.</li>
<li>Password.</li>
<li>Other information required by the platform.</li>
</ul>
<p>Users agree to provide accurate information and maintain the accuracy of their account details.</p>
<p>Users are responsible for maintaining the confidentiality of their login credentials and for activities conducted through their accounts.</p>
<p>Users must not create accounts for fraudulent purposes, impersonate other individuals or misuse another person&#x27;s account.</p>
<p>Nebra reserves the right to restrict, suspend or terminate accounts that violate these Terms.</p>
<h4>3. Use of Artificial Intelligence Services</h4>
<p>Nebra provides AI-powered services that generate responses based on user inputs and available system capabilities.</p>
<p>Users acknowledge that:</p>
<ul>
<li>AI-generated responses may sometimes contain inaccurate, incomplete or outdated information.</li>
<li>Responses are generated automatically and may not always reflect verified facts.</li>
<li>AI-generated content should be reviewed before being relied upon for important decisions.</li>
<li>Nebra does not guarantee that every response will be accurate, complete or suitable for a particular purpose.</li>
</ul>
<p>Nebra is intended to provide general assistance and does not replace qualified professional advice in areas such as medicine, law, finance or other specialized fields.</p>
<h4>4. Acceptable Use</h4>
<p>Users agree to use Nebra responsibly and lawfully.</p>
<p>Users must not use the platform to:</p>
<ul>
<li>Engage in unlawful activities.</li>
<li>Harass, threaten or abuse other individuals.</li>
<li>Generate content intended to facilitate fraud, deception or impersonation.</li>
<li>Distribute malicious software or harmful digital material.</li>
<li>Attempt unauthorized access to Nebra systems or infrastructure.</li>
<li>Interfere with the security, availability or operation of the platform.</li>
<li>Exploit platform vulnerabilities or bypass security controls.</li>
<li>Violate the intellectual property or privacy rights of others.</li>
<li>Use the platform in ways that violate applicable laws.</li>
</ul>
<p>Nebra reserves the right to investigate suspected misuse and take appropriate action.</p>
<h4>5. User Content and Submissions</h4>
<p>Users may submit text, images, documents, questions and other materials through Nebra.</p>
<p>Users retain ownership of content they submit, subject to rights belonging to third parties.</p>
<p>By submitting content, users grant Nebra permission to process, store and use that content only as reasonably necessary to operate, secure and provide the requested services, subject to the Privacy Policy.</p>
<p>Users are responsible for ensuring that they have the necessary rights and permissions to submit their content.</p>
<h4>6. AI-Generated Content</h4>
<p>Subject to applicable laws and third-party rights, users may use AI-generated outputs for personal or commercial purposes.</p>
<p>However, users are responsible for reviewing, verifying and ensuring that their use of generated content complies with applicable laws.</p>
<p>Nebra does not guarantee that generated content is unique, free from third-party rights or suitable for every intended use.</p>
<h4>7. Privacy and Data Protection</h4>
<p>Nebra respects user privacy and is committed to handling personal information responsibly.</p>
<p>Information collected through the platform may include account details, user submissions, conversations, technical information and usage data.</p>
<p>The collection, processing, storage, disclosure and protection of personal information are explained in the Nebra Privacy Policy.</p>
<p>By using Nebra, users acknowledge that their information will be handled in accordance with that policy.</p>
<h4>8. Service Availability and Modifications</h4>
<p>Nebra aims to provide reliable and accessible services.</p>
<p>However, uninterrupted availability is not guaranteed.</p>
<p>The platform may occasionally experience maintenance, technical problems, interruptions or temporary unavailability.</p>
<p>Nebra reserves the right to modify, introduce, suspend or discontinue features and services where reasonably necessary.</p>
<h4>9. Third-Party Services</h4>
<p>Nebra may rely on third-party infrastructure, hosting providers, AI technologies, payment processors and other external services to operate.</p>
<p>Such services may have their own terms, conditions and privacy practices.</p>
<p>Nebra is not responsible for independent third-party services beyond the responsibilities imposed by applicable law.</p>
<h4>10. Payments and Subscriptions</h4>
<p>Certain Nebra features may be offered through paid subscriptions or other payment arrangements.</p>
<p>Where applicable, users will be informed of relevant prices, billing arrangements, subscription periods and cancellation conditions before making a purchase.</p>
<p>Users agree to provide accurate payment information and authorize applicable charges.</p>
<p>Refunds, cancellations and payment disputes will be handled in accordance with the applicable payment terms and consumer protection laws.</p>
<h4>11. Account Suspension and Termination</h4>
<p>Nebra may restrict, suspend or terminate access to an account where:</p>
<ul>
<li>These Terms are violated.</li>
<li>The account is used for unlawful activities.</li>
<li>Security risks or fraudulent activities are identified.</li>
<li>Continued access creates a risk to the platform or its users.</li>
<li>Termination is otherwise permitted or required by applicable law.</li>
</ul>
<p>Users may stop using Nebra and request account deletion through the available account management or support channels.</p>
<h4>12. Intellectual Property</h4>
<p>Nebra&#x27;s name, branding, logos, software, platform design, interface and proprietary technology are protected by applicable intellectual property laws.</p>
<p>Users must not reproduce, distribute, modify or commercially exploit Nebra&#x27;s proprietary materials without appropriate authorization.</p>
<p>Nothing in these Terms transfers ownership of Nebra&#x27;s intellectual property to users.</p>
<h4>13. Disclaimer of Warranties</h4>
<p>To the extent permitted by applicable law, Nebra is provided on an &quot;as available&quot; basis.</p>
<p>Nebra makes no guarantee that:</p>
<ul>
<li>AI responses will always be accurate.</li>
<li>Services will always be uninterrupted.</li>
<li>All errors or technical issues will be corrected immediately.</li>
<li>Every feature will remain available indefinitely.</li>
</ul>
<p>Nothing in these Terms excludes warranties or rights that cannot legally be excluded.</p>
<h4>14. Limitation of Liability</h4>
<p>To the extent permitted by applicable law, Nebra and its operator shall not be liable for indirect, incidental or consequential losses arising from the use of the platform.</p>
<p>This includes losses resulting from reliance on inaccurate AI-generated information, service interruptions or unauthorized access resulting from circumstances beyond reasonable control.</p>
<p>Nothing in these Terms excludes liability where such exclusion is prohibited by law, including liability for fraud, deliberate misconduct or other non-excludable legal responsibilities.</p>
<h4>15. Changes to These Terms</h4>
<p>Nebra may update these Terms from time to time to reflect changes in its services, technology, legal requirements or business operations.</p>
<p>Where significant changes are made, users will be notified through appropriate communication channels.</p>
<p>Continued use of Nebra after updated Terms become effective constitutes acceptance of the revised Terms, to the extent permitted by applicable law.</p>
<h4>16. Governing Law</h4>
<p>These Terms shall be governed by and interpreted in accordance with the laws of Uganda, unless applicable mandatory laws require otherwise.</p>
<p>Any disputes arising from the use of Nebra shall be handled by the competent courts or dispute resolution mechanisms applicable under the law.</p>
<h4>17. Contact Information</h4>
<p>For questions, complaints or concerns regarding these Terms, users may contact Nebra through:</p>
<p>Platform: Nebra</p>
<p>Email: [Insert Official Support Email]</p>
<p>Website: [Insert Official Website]</p>
<p>Operator/Company: [Insert Legal Company Name]</p>
<hr>
<p>End of Terms and Conditions</p>
<p>© Nebra. All rights reserved.</p>')
ON CONFLICT (doc_key) DO UPDATE SET
    title = EXCLUDED.title,
    version = EXCLUDED.version,
    body_html = EXCLUDED.body_html,
    updated_at = NOW();

CREATE TABLE IF NOT EXISTS email_verifications (
    email VARCHAR(255) PRIMARY KEY,
    otp_code VARCHAR(6) NOT NULL,
    expires_at TIMESTAMPTZ NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

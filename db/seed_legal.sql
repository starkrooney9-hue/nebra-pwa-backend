CREATE TABLE IF NOT EXISTS legal_documents (
  doc_key TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  version TEXT NOT NULL DEFAULT '2026-12-24',
  body_html TEXT NOT NULL,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO legal_documents (doc_key, title, version, body_html)
VALUES
(
  'privacy',
  'Nebra Privacy Policy',
  '2026-12-24',
  $$<p><strong>Effective Date:</strong> 24 December 2026 | <strong>Last Updated:</strong> 24 December 2026</p>
  <h4>1. Introduction</h4><p>Nebra values the privacy and security of its users. This Privacy Policy explains how Nebra collects, processes, stores, uses, shares and protects personal information when users access or use its artificial intelligence platform across Nebra's website, applications, account services and AI-powered features. By using Nebra, you acknowledge that you have read this Privacy Policy.</p>
  <h4>2. Information We Collect</h4><p><strong>2.1 Account Information:</strong> Full name, email address, phone number, password credentials (stored using secure password-hashing methods rather than readable text), profile picture, and voluntarily provided profile details.</p><p><strong>2.2 Conversations and User Submissions:</strong> Text messages and questions, images and photographs, documents and other uploaded files, audio recordings or voice messages where supported, and other submitted inputs processed to generate AI responses.</p><p><strong>2.3 Technical and Usage Information:</strong> Device type, operating system, browser information, IP address, login records, usage activity, error reports, and security/diagnostic information.</p>
  <h4>3. How We Use Information</h4><p>Creating and managing accounts, authenticating logins, providing AI conversations, processing uploads, maintaining history where supported, improving reliability, detecting fraud or abuse, customer support, subscriptions/payments, and legal compliance. Personal information is not used for incompatible purposes without an appropriate legal basis.</p>
  <h4>4. Artificial Intelligence and Conversation Data</h4><p>Submissions may be processed by Nebra infrastructure and authorized third-party AI providers, and stored according to settings/features. Avoid submitting passwords, financial credentials, or highly sensitive data unless explicitly required with safeguards. AI responses are not guaranteed to be accurate or suitable for every purpose.</p>
  <h4>5. Data Storage and Security</h4><p>Reasonable technical and organizational measures (encryption, access controls, authentication, monitoring) protect data, though no internet system can guarantee absolute security. Keep credentials confidential.</p>
  <h4>6. Sharing of Information</h4><p>Nebra does not sell users' personal information. Sharing may occur with authorized hosting/cloud providers, AI providers, payment processors, security/technical providers, professional advisers, or law enforcement where legally required.</p>
  <h4>7. Data Retention</h4><p>Retained only as long as reasonably necessary for service delivery, operations, legal compliance, and dispute resolution, then deleted or disposed of appropriately.</p>
  <h4>8. User Rights and Data Control</h4><p>Subject to applicable law, users may request access, correction, deletion, processing details, objection, restriction, consent withdrawal, or account closure/deletion, subject to legal retention rules.</p>
  <h4>9. Cookies and Similar Technologies</h4><p>Used for sessions, preferences, functionality, performance monitoring, and security; manageable via browser or platform settings.</p>
  <h4>10. Children's Privacy</h4><p>Not intended for children below the minimum legally permitted age without required parental/guardian authorization.</p>
  <h4>11. International Data Transfers</h4><p>Data may be processed in other countries with safeguards consistent with applicable data protection laws.</p>
  <h4>12. Changes to This Privacy Policy</h4><p>Updates may occur; significant changes will be communicated via platform notifications or other channels.</p>
  <h4>13. Contact and Privacy Requests</h4><p>Platform: Nebra | Privacy Contact: [Insert Official Privacy Email] | Support Email: [Insert Official Support Email] | Website: [Insert Official Website] | Operator/Company: [Insert Legal Company Name]</p>
  <h4>14. Applicable Law</h4><p>Interpreted in accordance with applicable data protection and privacy laws, including the laws of Uganda.</p>
  <p><small>© Nebra. All rights reserved.</small></p>$$
),
(
  'terms',
  'Nebra Terms and Conditions',
  '2026-12-24',
  $$<p><strong>Effective Date:</strong> 24 December 2026 | <strong>Last Updated:</strong> 24 December 2026</p>
  <h4>1. Introduction</h4><p>These Terms and Conditions govern access to and use of Nebra's AI platform, website, applications, and services. Creating an account or using Nebra means you accept these Terms.</p>
  <h4>2. Eligibility and Account Registration</h4><p>Provide accurate registration details, keep credentials confidential, and do not create fraudulent accounts or impersonate others. Nebra may restrict, suspend, or terminate violating accounts.</p>
  <h4>3. Use of Artificial Intelligence Services</h4><p>AI outputs may be inaccurate, incomplete, or outdated and do not replace qualified medical, legal, financial, or other professional advice.</p>
  <h4>4. Acceptable Use</h4><p>No unlawful acts, harassment, fraud/impersonation, malware, unauthorized access, interference, vulnerability exploitation, or privacy/IP violations.</p>
  <h4>5. User Content and Submissions</h4><p>You retain ownership of your submissions (subject to third-party rights) and grant Nebra permission to process and store them as needed to operate and secure the service.</p>
  <h4>6. AI-Generated Content</h4><p>You may use outputs for personal or commercial purposes subject to law and third-party rights, and remain responsible for verifying them.</p>
  <h4>7. Privacy and Data Protection</h4><p>Handled as described in the Nebra Privacy Policy.</p>
  <h4>8. Service Availability and Modifications</h4><p>Provided on an operational basis without guaranteed uninterrupted uptime; features may be modified, suspended, or discontinued.</p>
  <h4>9. Third-Party Services</h4><p>External hosting, AI, and payment providers are governed by their own terms and policies.</p>
  <h4>10. Payments and Subscriptions</h4><p>Pricing, billing cycles, renewals, cancellations, and refunds follow disclosed terms and applicable consumer laws.</p>
  <h4>11. Account Suspension and Termination</h4><p>Accounts may be suspended or terminated for violations, abuse, security risks, or legal requirements; users may request deletion.</p>
  <h4>12. Intellectual Property</h4><p>Nebra branding, logos, software, UI, and technology remain protected; no ownership transfers to users.</p>
  <h4>13. Disclaimer of Warranties</h4><p>Provided "as available" to the extent permitted by applicable law.</p>
  <h4>14. Limitation of Liability</h4><p>No liability for indirect, incidental, or consequential losses to the extent permitted by law, excluding non-excludable legal responsibilities.</p>
  <h4>15. Changes to These Terms</h4><p>Significant updates will be notified; continued use after the effective date constitutes acceptance where permitted.</p>
  <h4>16. Governing Law</h4><p>Governed by and interpreted under the laws of Uganda, subject to mandatory law.</p>
  <h4>17. Contact Information</h4><p>Platform: Nebra | Email: [Insert Official Support Email] | Website: [Insert Official Website] | Operator/Company: [Insert Legal Company Name]</p>
  <p><small>© Nebra. All rights reserved.</small></p>$$
)
ON CONFLICT (doc_key) DO UPDATE SET
  title = EXCLUDED.title,
  version = EXCLUDED.version,
  body_html = EXCLUDED.body_html,
  updated_at = NOW();

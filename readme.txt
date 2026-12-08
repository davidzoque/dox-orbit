=== Dox Orbit ===
Contributors: doxstudio
Tags: email marketing, newsletter, woocommerce, subscribe form, double opt-in
Requires at least: 6.5
Tested up to: 7.0
Requires PHP: 7.4
Stable tag: 0.5.3
License: GPLv2 or later
License URI: https://www.gnu.org/licenses/gpl-2.0.html

Email marketing for WordPress and WooCommerce from your own site: forms with double opt-in, a block editor, campaigns and reports.

== Description ==

Dox Orbit keeps your list inside your WordPress:

* Subscription forms in a page (shortcode or Elementor widget), as a pop-up or as a bottom bar.
* Double opt-in with a confirmation email you can edit.
* A block editor with a live preview of the exact email that goes out, or paste your own HTML code (a full email, or an HTML block among the others).
* Sending in batches through the WordPress email (the same one WooCommerce uses), with an hourly cap so the website emails always have room. Amazon SES optional.
* One-click unsubscribe (RFC 8058) in every email.
* Reports: opens, clicks, first 24 hours, links, email providers, and resend to who did not open.
* Automatic welcome email, one per language with Polylang.
* Bounce handling: reads a dedicated mailbox by IMAP every hour and marks addresses that do not exist as Bounced, so Orbit stops writing to them.

== Frequently Asked Questions ==

= How do I set up bounce handling? =

Recommended: create a mailbox only for bounces on your own hosting, for example bounces@yourdomain.com (in cPanel: Email Accounts). In Orbit, go to Settings > Bounces, enter its address, the IMAP server (usually mail.yourdomain.com, port 993) and its password, press Test connection and turn it on. Orbit reads it by IMAP every hour and marks the addresses that do not exist as Bounced.

Do not use a mailbox that someone reads, like info@ or sales@: Orbit tidies the bounce mailbox and it should only receive bounces.

= Which mailboxes work for bounces? =

Any mailbox that allows IMAP with a password. Hosting mailboxes (cPanel, Plesk and similar) work directly. Gmail and Google Workspace need an app password. Microsoft 365 and Outlook.com no longer allow IMAP with a password, so use a mailbox on your hosting instead. If you send with Amazon SES, SES receives the bounces itself and this mailbox will not get them.

== Changelog ==

= 0.5.3 =
* Updates are now read from a static file attached to each GitHub release (`info.json`) instead of the GitHub API, so checking for updates on demand no longer runs into GitHub's hourly request limit, which every site on the same server shares.

= 0.5.2 =
* The card in the Dox Plugins panel shows the full name, Dox Orbit.

= 0.5.1 =
* Settings > Bounces now recommends a mailbox only for bounces on your own hosting, explains which mailboxes work (hosting, Gmail with an app password; not Microsoft 365) and warns when the bounce mailbox is the same one the emails come from.
* New FAQ on how to set up bounce handling.

= 0.5.0 =
* New HTML block: add your own HTML among the other blocks. It is cleaned for email when saved and when sent, shown in a code editor with a live preview, and its links are tracked like any other.
* New campaigns made from pasted HTML code (also for the welcome email): choose «Paste HTML code» when you create a campaign, or switch an existing one. Your blocks are kept when you switch, so you can go back.
* For pasted code, Orbit removes what email apps do not allow (scripts, forms, iframes, event handlers, javascript: links), moves the CSS of the style tags into each element, fills the fields, adds the hidden preview text, tracks the clicks, adds the open-tracking pixel and builds the plain-text version.
* Never without an unsubscribe link: if your code has none (a link with {unsubscribe_url}), Orbit adds its standard footer at the end. {view_in_browser_url} is available too.
* Import an .html file into the editor. Warnings that do not block anything: over 102 KB (Gmail clips it), images with relative or http:// addresses or without alt text, CSS that email apps ignore, external fonts.
* WebP and AVIF images are flagged: Outlook for Windows does not show them.
* Campaigns without a language use the default language of the public site (Polylang) for the footer and unsubscribe texts.
* The "view in browser" page is served with a strict Content-Security-Policy.
* Database: two new columns in the campaigns table (format and html).

= 0.4.0 =
* Automatic bounce handling: Orbit sends with a dedicated mailbox as the return address, reads it by IMAP every hour (no PHP imap extension needed, encrypted connection with a verified certificate) and marks addresses that do not exist as Bounced. Mailbox full and similar temporary problems only warn: after 3 without a click in between, the address is marked as Bounced. Auto-replies and delay notices are ignored.
* Plus addressing (VERP): each email's return address is mailbox+token@domain, so bounces that do not quote the original message are still matched to the right person. Bounces that cannot be verified are never deleted.
* New Bounces tab in Settings with a Test connection button, and the last check shown under it.
* Reports show bounced emails (count, percentage and a list with the reason). The dashboard list health includes bounces.
* The welcome email cards always show the Report link, even with 0 sent.
* Reports count delivered emails without the bounced ones, and open, click and unsubscribe rates are measured on delivered emails.

= 0.3.0 =
* Welcome email per language (Polylang): one per site language, each sent to the subscribers who signed up in that language, with its own on/off switch. The unsubscribe link and footer also come out in that language.

= 0.2.2 =
* Logo: «orbit» in the same weight as the Dox Studio lockups.

= 0.2.1 =
* The Dox Orbit logo in the panel.

= 0.2.0 =
* New name: Dox Newsletter is now Dox Orbit. Shortcode [dox_orbit].

= 0.1.1 =
* The postal address hint now says what CAN-SPAM asks for.

= 0.1.0 =
* First version.

# Lead Capture

A lead form (shown as Lead Capture Gates in the video editor) pauses the video at a chosen second and asks the viewer for their details before the video plays on. Lead forms live under Lead Capture in the sidebar and can be added to any number of videos.

## Fields

Every form asks for an email address. You can also show a name field ("Show name input"), a phone field ("Show phone field") and one custom field with your own label, such as Company. Email ("Require email to continue"), phone ("Require phone to continue") and the custom field ("Required") can each be required.

## Required and skippable forms

The video pauses while the form is on screen. If anything on the form is required, the viewer has to fill it in to keep watching. If nothing is required, the form shows Skip. Once the viewer submits or skips, the video plays on from there. A form at second 0 comes up before the video starts: the viewer answers it, then presses play. On a video with Autoplay, set the form to second 1 or later, because a form at second 0 doesn't stop that video: it plays on without sound behind the form. A submitted or skipped form is not shown again on that video in the same browser tab.

## Look

Pick a style: Classic, Split, Glass, Minimal or Transparent. Choose whether to dim the video behind the form ("Dim the video behind") and the button style. "Keep submit button pinned" keeps the button visible on small players while the fields scroll. Under Colors, a Form Color sets the panel behind the form and a Field Color sets the boxes viewers type in, as codes like #0f172a; the text turns black or white so it always reads. Leave them empty to keep the dark panel. A Transparent form has no panel, so only the field colour applies.

## Sending leads to other apps

Under "Send leads to other apps", turn on "Send each new lead to a webhook URL" and paste the https:// address the receiving app gives you. "Send test lead" sends a sample lead so you can check that it arrives. Vidzy has no built-in CRM or email-marketing integrations.

## New-lead emails

On the Leads page, "Email me when a new lead comes in" sends one short email per lead to the email you sign in with, with the lead's details, the video and the second of the video it was given at. It is one setting for the whole account and is off until you turn it on. At most 30 emails are sent an hour; leads beyond that are still saved.

## The Leads page

Leads lists every captured lead. Search matches email, name, phone, custom field, video and form. Filters: the video, a From and To date, Has phone, Has custom field, and Show (All leads, Real leads only or Previews only). A lead sent while you tried a video in the dashboard's preview carries a Preview label ("Sent from a preview in your dashboard").

## Exporting leads

Pick the Export format (CSV, Excel (.xls) or PDF), then click Export filtered for the leads that match your filters, or Export all. The PDF is a printable list: very long values are shortened and letters outside plain English (such as é) are left out, so use CSV or Excel for a complete copy.

## Deleting leads

Tick leads and click Delete selected. The leads and everything the viewers typed are removed from your leads and exports, and this cannot be undone. Your analytics still count the form as filled in. Deleting a video does not delete its leads; they keep the video's title.

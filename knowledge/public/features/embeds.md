# Sharing and Embedding

Every saved video has a Direct Link and an Embed Code on its Embed tab.

## Direct link

"Share this URL directly": the Direct Link opens the video's player alone on a black page, with the same password, CTAs, popups and lead forms as the embed code.

## Embed code

Click "Copy embed code" and paste the whole code into your page. It works on WordPress, Webflow, ClickFunnels and any platform that accepts HTML embeds. The player scales with your page, keeps its space while loading and only loads when a visitor scrolls near it. The code takes the video's aspect ratio: 16:9 fills its column, 9:16 is at most 360 px wide, and 1:1 and 4:5 at most 480 px.

If your site drops a part of the code (allow="autoplay"), a YouTube video may not start in Chrome, or may stop when a viewer clicks for the sound.

Embed codes copied before 23 December 2026 still work but keep a fixed size; copy the code again to get the responsive one. After changing a video's aspect ratio, paste the new code where the video is already embedded, because the old code keeps the old shape.

## Search engine data

"Search engine data (optional)" is a snippet to paste on the same page as the embed code, so search engines can show the page as a video result. It needs a thumbnail and is not offered for password-protected videos. Vidzy cannot promise that a search engine shows the page as a video result.

## Full View

Full View ("Expand to viewport") is under Playback Options on the video's Source tab, but it doesn't change the player's size today: the player always fills the space its embed code gives it. Viewers can watch full screen with the player's full-screen button or the F key.

## Custom domains

In Settings, under Custom Domain, enter a subdomain such as videos.yourdomain.com (no http or https). The setup checklist shows a CNAME record to point at Vidzy and a TXT record to add. Save the domain, then click Verify DNS. Once the domain is active, your video links use it. If the SSL certificate can't be issued, check that the CNAME still points to Vidzy and isn't proxied (on Cloudflare, set it to "DNS only"), then click Verify DNS again. Whether your plan includes custom domains is shown in Settings; vidzyplayer.com/pricing lists the plans.

## A/B tests and playlists

An A/B test and a playlist each have their own embed code, which you put on your page in place of a single video's code. See A/B Tests and Playlists.

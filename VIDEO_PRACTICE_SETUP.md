# YouTube Video Practice Setup

The Video Practice panel imports Japanese captions only for videos the Google
account can edit. It uses the official YouTube Data API; it does not scrape
public video transcripts.

## Configure Google OAuth

1. In Google Cloud Console, enable **YouTube Data API v3**.
2. Create a **Web application** OAuth client and add this exact authorized
   redirect URI (adjust the host/port to match how the app is opened):

   `http://127.0.0.1:5000/api/youtube/oauth/callback`
3. Configure the OAuth consent screen and add the app's users as test users if
   the consent screen is still in testing.
4. Set these server-side environment variables before starting Flask:

   ```text
   YOUTUBE_OAUTH_CLIENT_ID=your-client-id
   YOUTUBE_OAUTH_CLIENT_SECRET=your-client-secret
   YOUTUBE_OAUTH_REDIRECT_URI=http://127.0.0.1:5000/api/youtube/oauth/callback
   ```

   Do not put the client secret in browser code or commit it to source control.
   In production, set a stable `FLASK_SECRET_KEY` shared by all app workers so
   the OAuth state stored in the signed session can be validated on callback.

The official caption download endpoint requires Google's
`youtube.force-ssl` OAuth scope. Google describes this as a caption-management
scope, so the consent screen grants more than read-only access. The app only
uses the access token to list and download a Japanese caption track, then
discards it; it does not store OAuth tokens. The Google account must be able to
edit captions for the selected video. If no Japanese caption track is
available, the app reports that the transcript was not found.

For production, register the HTTPS callback URL used by the deployment and set
the same URL in `YOUTUBE_OAUTH_REDIRECT_URI`.

## Video Study Data

- Imported captions are kept in the current browser session and are not saved
  on the server.
- Furigana is generated locally with PyKakasi.
- Word meanings and JLPT tags are looked up from Jisho; some words have no JLPT
  tag. The interface links back to Jisho and attributes JMdict.
- Favorite words are stored in this browser's local storage and do not sync
  between devices or accounts.
- PyKakasi is distributed under GPL-3.0-or-later; review its license before
  redistributing an application that includes it.

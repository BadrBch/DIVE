# DVRC WEBSITE TEMPLATE

To configure the website, most information must be modified in JSON documents. Any modifications applied on Github will be pulled (impacted) on the website 10 minutes later.

- **[_config.json](_config.json)** (config file)
   - event_type : *Conference / Workshop / Roundtable / Summer-school*
   - menu_X : *1* (show) / *0* (hide)
   - logo : top left logo
   - index : event name shown in the bar (web browser)
   - title : Title shown on top the web page
   - when : date "*YYYY-MM-DD*" use for the countdown
   - when_long : long version which can give starting and ending dates
   - contact : text with email
   - accounts : Devinci official accounts
   - images : list of images that are shown on top of the index web page. Images must be put in folder "images/". The linked URL corresponds to the reference for copyrights (even for open images)
   - background_image : light / dark (to show the logo on dark or light background)

- **[_about.json](_about.json)** / **_about_en.json** (main information)
  - verbatim : HTML text that describes the event. You can use HTML tags <i>italic</i>, <b>bold</b>, etc. **No line break!!!** otherwise, the JSON document is not readable.
  - lieu : short description of the location on the index page
  - axis : themes provided during the event
  - where : concrete address
  - where_long : long description on the location page
  - register : Registration link for attendees

- **[_committee.json](_committee.json)** (Program and Organization Committee)
  - scientific / organization : list of members (name, photo, CV link, title and establishment)

- **[_schedule.json](_schedule.json)** / **_schedule_en.json**
  - list of list of events. One list per day
  - time : french / english version
  - type : keynote / break / lunch / session
  - For keynote type : image (squared photo), speakerTitle, etablissement, title (of the speach), link (put PDF files in the "workshops/" folder and link it here), description (short abstract of the speach)

- **[_sponsors.json](_sponsors.json)**
  - list of logos of sponsors and link to the website.
  
# Workshop files
It's possible to create a page dedicated to some content (links, files, etc.). To achieve this, you need:
- Create a JSON document (copy of "[workshops/example.json](workshops/example.json)"), the file name is the reference
- Link it with "[workshops.php?workshop=example](workshops.php?workshop=example)"

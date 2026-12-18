> © 2026 Launchr, Inc. Part of mtm-cto-ghl-member-portal-builder. See LICENSE.md at the skill root.

# The Portal Steps

Thirteen steps, 0 to 12. Each step has: what it is for, the clicks by hand, what Claude can do, and the official GoHighLevel help articles. Show the help links as the article titles, linked. Never paste a bare address.

GoHighLevel moves menus and renames buttons. If the member's screen does not match a step, ask them to describe or screenshot what they see, then adapt. Never guess.

The member's own values (theme name, instructor heading, name, title, button text) come from the portal standard set in Workflow step 3.

Getting started help for the whole build: [How to build courses and membership sites](https://help.gohighlevel.com/support/solutions/articles/48001141015-how-to-build-courses-membership-sites) and [Getting started: launch a course](https://help.gohighlevel.com/support/solutions/articles/155000005072-getting-started-launch-a-course).

## Step 0: Create the course

For: a course that does not exist yet. Already built? Skip to Step 1.

By hand:
1. Left menu: Client Apps, Courses, Course Products. (Some accounts say Memberships or Courses.)
2. Click Create New, pick a blank course, name it with the public course name.
3. Outline tab: add the modules, a lesson per video, upload the videos, set each lesson to Published. A course with no published lessons shows learners an empty page.

Claude can: create the course product with its name (connector). The member adds the modules and uploads the videos. Lesson posts: see lesson-workflow.md.

Help: [How to build courses and membership sites](https://help.gohighlevel.com/support/solutions/articles/48001141015-how-to-build-courses-membership-sites) and [Import video from Media Storage into a lesson](https://help.gohighlevel.com/support/solutions/articles/155000007395-courses-import-from-media-storage).

## Step 1: Know the tabs

Seven tabs matter: Outline (modules and lessons), Settings (name, descriptions, images, learning options), Customize (theme, banner, instructor block), Offers (which offers include the course), Comments, Credentials, Community Groups. Leave Live Sessions and Pricing alone: learners get courses through offers (Step 11).

Claude can: explain only. Nothing changes in this step.

Help: [Edit courses with the new course editor](https://help.gohighlevel.com/support/solutions/articles/155000007613-edit-membership-courses-with-the-new-course-editor).

## Step 2: Title, description and thumbnail

These show on the course page, the checkout page and the library hover card.

By hand, in the Settings tab:
1. Title: the public course name. No internal words ("v2", "draft", "test", "do not use"), no double spaces.
2. Description: the long version (formula in copy-and-voice.md).
3. Course thumbnail: upload the 1280 x 720 cover (prompt in image-prompts.md).
4. Course tags: leave Language, Difficulty and Topic empty.
5. Save.

Claude can: write the title check and both descriptions in the member's voice, write the thumbnail prompt, and set the title, description and thumbnail (connector) once the member has uploaded the image and pasted its Media Storage address. Course tags: browser or by hand.

Help: [Tags in courses](https://help.gohighlevel.com/support/solutions/articles/155000008272-tags-in-courses).

## Step 3: Logo, favicon and learning options

The same logo and favicon on every course, so the portal never changes look between courses.

By hand, in the Settings tab:
1. Logo: 640 x 640. Favicon: 32 x 32 (the browser tab icon).
2. Turn on: auto-play next lesson, auto-play first lesson, auto-complete lessons.
3. Show auto-generated captions: on. Captions get created for every video. In Step 12, check that captions start off with a CC button learners can tap. If they show by default, switch this back off.
4. Do not click Apply to all courses: it changes every course in the account.
5. Save.

Claude can: set the logo and favicon (connector). The learning toggles and captions are not reachable through the connector: browser or by hand.

Help: [Learner controls and lesson auto-progression](https://help.gohighlevel.com/support/solutions/articles/155000008170-courses-learner-experience-controls-and-lesson-auto-progression) and [Closed captions and subtitles for video courses](https://help.gohighlevel.com/support/solutions/articles/155000005182-adding-closed-captions-and-subtitles-to-your-video-courses). GoHighLevel's captions article covers uploaded caption files; it does not cover the auto-generated toggle.

## Step 4: Hide comments

Questions go to the member, not onto the lesson page.

By hand, in the Comments tab:
1. Filter: All Modules.
2. New Comment Privacy: Instructor Only.
3. Under Comments by Module, switch every module from Enabled to Hidden.
4. Save if the tab shows a Save button.

Claude can: set comment privacy and hide every module, one module per change (connector).

Help: [How to manage comments in memberships](https://help.gohighlevel.com/support/solutions/articles/48001220388-how-to-manage-comments-in-memberships).

## Step 5: Leave credentials and groups empty

No certificates, badges or community groups on the course. "No credentials yet" is correct. Do not click Attach Credential. Leave Community Groups empty.

Claude can: check both tabs (browser) and report anything attached. Removing anything waits for the member's yes.

Help: [Course completion certificates](https://help.gohighlevel.com/support/solutions/articles/155000004599-default-certificates-in-courses-category-completion-certificate) and [Courses inside community groups](https://help.gohighlevel.com/support/solutions/articles/155000001238-learning-tab-courses-).

## Step 6: Make the header image

The one picture that changes from course to course: a photo about the topic under a dark gradient, 1920 x 1161.

By hand:
1. Run the header prompt from image-prompts.md in the member's image tool.
2. In a design tool, make a 1920 x 1161 page per course: the photo, with a gradient rectangle over it that is strongest on the left, where the title sits.
3. Download as JPG and upload it to Media Storage.

Claude can: write the filled-in prompt and the gradient colors from the member's brand. The member makes the image in their own tool.

Help: [The complete guide to Media Storage](https://help.gohighlevel.com/support/solutions/articles/155000002707-complete-guide-to-media-storage) and [Media file size limits](https://help.gohighlevel.com/support/solutions/articles/48001216629-media-storage-file-upload-limits).

## Step 7: Apply the theme

One theme on every course. Changes go live for learners the moment they are saved, so do this before learners arrive or outside busy hours.

By hand:
1. Customize tab. Current Theme should be the member's saved theme, marked Active.
2. First course ever: Browse Templates, pick one, finish Steps 8 to 10, then save it as the member's own template (for example "Portal v1"). Every later course: pick it from My Templates.
3. Click Customize to open the editor.

Claude can: apply the theme in the member's browser, stopping before the apply and every save (browser).

Help: [The theme customizer for courses](https://help.gohighlevel.com/support/solutions/articles/155000004888-new-theme-customizer-for-courses) and [The new theme for courses](https://help.gohighlevel.com/support/solutions/articles/155000004147-new-theme-for-courses).

## Step 8: Upload the header

In the theme editor: Pages dropdown Product, Layout, Background Image: upload the Step 6 header. The banner shows it.

Claude can: set it in the member's browser (browser).

Help: [The theme customizer for courses](https://help.gohighlevel.com/support/solutions/articles/155000004888-new-theme-customizer-for-courses).

## Step 9: Fill in the banner

The theme does not copy the title and description from Settings. In the theme editor, Hero, Course Info:
1. Course Title: the course name (a shorter or all-caps version reads well).
2. Course Description: the short version, one or two sentences, about 150 characters.
3. Button Text: the member's button text.

Claude can: write the short description and type all three fields in the member's browser (browser).

Help: [The theme customizer for courses](https://help.gohighlevel.com/support/solutions/articles/155000004888-new-theme-customizer-for-courses).

## Step 10: Set the instructor block

The same heading, name, title and photo on the course page and on every lesson.

By hand, in the theme editor:
1. Sidebar, Instructor: Visibility Show, Headshot Show, the same headshot on every course.
2. Heading, Name, Title from the member's standard.
3. Switch Pages to Lesson: the same block shows beside the lesson.
4. Save Changes at the top right.

Claude can: set the Settings instructor fields and headshot (connector) and the theme block (browser). Use the same words in both places.

Help: [The theme customizer for courses](https://help.gohighlevel.com/support/solutions/articles/155000004888-new-theme-customizer-for-courses).

## Step 11: Give learners access with an offer

An offer is what a buyer receives. Learners reach a course only through an offer. See claude-paths.md, Offers, before any change.

By hand:
1. No offer yet: Client Apps, Courses, Offers, Create New. Name it, add the course under Add Products, set the price (or free for a bonus), publish, then connect it to what the checkout sells.
2. Existing offer: Offers, the pencil on the offer's row, Add Products, select the course. Never click the small x on another course: it removes that course from everyone in the offer.
3. The dialog "Give this product to existing offer members": every learner already in the offer gets the course now. The default gives it only to future buyers. The member's call.
4. Confirm. Save and Publish.

Claude can: ask the existing-members question first. Future buyers only: add the course to the offer after the member's yes (connector). Existing members too: the member does the add, because only GoHighLevel's screen shows that choice.

Help: [Attach a product to a membership offer](https://help.gohighlevel.com/support/solutions/articles/155000000213-how-to-create-a-product-and-attach-it-to-a-membership-course-offer), [Grant course access with workflows](https://help.gohighlevel.com/support/solutions/articles/155000002845-how-to-grant-access-to-membership-courses-using-workflows) and [The Course Grant Offer workflow action](https://help.gohighlevel.com/support/solutions/articles/155000003378-workflow-action-course-grant-offer).

## Step 12: Check it as a learner

Two minutes that catch most mistakes.
1. Customize tab: Preview next to the active theme, or log in as a test contact who has the offer.
2. The library card shows the thumbnail. Hover it: the description shows.
3. The course page shows the header, banner text, button and instructor block.
4. Open a lesson: the instructor block is there, comments are hidden, captions start off with a CC button.

Claude can: walk the member through it and record what they see, or look in the browser (browser).

Help: [Magic links in memberships](https://help.gohighlevel.com/support/solutions/articles/48001207804-magic-links-in-memberships-courses-), [Admin preview for courses](https://help.gohighlevel.com/support/solutions/articles/155000006758-course-preview-and-drip-scheduling-improvements) and [The unified client portal](https://help.gohighlevel.com/support/solutions/articles/155000008455-unified-client-portal-experience).

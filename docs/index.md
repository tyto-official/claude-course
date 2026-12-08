---
title: Claude App Fundamentals
---

<div class="course-hero" markdown="1">

<div class="course-hero__copy" markdown="1">

<p class="course-eyebrow">A beginner course with Joel Thyberg</p>

# Claude App Fundamentals

Learn how an AI agent works, then follow along in the Claude app: chats, projects, connectors, skills and scheduled tasks. Episodes 3 to 7 come with the prompts and files used in the videos.

<!-- course:facts -->

[Start with episode 1](#from-model-to-agent){ .md-button .md-button--primary }
[Practice files](#practice-files){ .md-button }

</div>

<figure class="course-hero__art">
  <img src="assets/hero-claude.webp" alt="The Claude app's home screen with 'Welcome to Claude App Fundamentals' typed in the message box, and a hand-drawn chef standing behind it." width="1200" height="900" fetchpriority="high">
</figure>

</div>

<div class="course-intro" markdown="1">

Watch an episode, then try it yourself with the same prompts and files. You need a Claude account to follow along in the app. Claude may answer differently than in the video, so use the checkpoints to compare the result with the source material. Lyserno, the company in the exercises, is fictional.

</div>

<!-- course:episodes -->

## From Model to Agent { #from-model-to-agent }

<p class="course-section-label">Episode 01 · The basics</p>

<!-- video:film-01 -->

A language model can analyse and write text. To read a file, search for information or create a document, it needs a system around it. The video uses a kitchen to show how the parts fit together.

| Part | What it does | In the kitchen |
| --- | --- | --- |
| Model | Interprets what you send and writes an answer. | The chef |
| Instructions | Describe the task and how it should be done. | The house rules and the order slip |
| Context | The information the model has in front of it while it works. | The counter |
| Tools | Do things, such as reading files or searching the web. | The oven and other equipment |
| Skills | Describe how a certain type of task should be done. | The recipe binder |
| Memory | Saves information that can be used later. | The notebook |

When the model and the system work towards a goal, carry out steps and check the result, we have what this course calls an AI agent.

### Think it through

Say you want to compare three quotes and get a table with prices and terms.

1. What material does Claude need?
2. What should the finished table contain?
3. How can you check that the result is right?

You don't need to open the app yet. Try to describe the task so clearly that you can tell when it's done.

An answer can sound confident and still be wrong. Check the details that matter against the source. Instructions help the model do the right thing, but they don't replace permissions and checks.
{ .course-takeaway }

## Claude and Copilot { #claude-and-copilot }

<p class="course-section-label">Episode 02 · The model and the app</p>

<!-- video:film-02 -->

A model and an app are different things. Anthropic makes the Claude models and the Claude app. Copilot is Microsoft's name for several AI products, where models are one part of the system.

The same model can give different results in two apps. The instructions, tools, permissions and material around the model decide what it can do. In the kitchen picture, it's the same chef in different kitchens.

### Start from the task

When you decide where to do a task, check:

- Is the material already there, or do you need to attach it?
- Can the app create the result you want, such as a document or a spreadsheet?
- Do you have access to the connections and features the task needs?
- How will you review the result?

Which features you see depends on your account, your licence and your organisation's settings.

### Think it through

Pick a task you do regularly at work. Write down what material it needs and what result you want. Then use the questions above to decide which app suits the task.

The model's name doesn't tell you everything. Look at what material and tools the app can actually use.
{ .course-takeaway }

## Getting Started with the Claude App { #getting-started }

<p class="course-section-label">Episode 03 · Write, follow up and use files</p>

<!-- video:film-03 -->

Start on [Claude's download page](https://claude.com/download). Install the app for your computer and sign in with the account you'll use. If you have an account through work, follow your workplace's instructions.

The video covers choosing a model, uploading files, finding your chats and the settings. Names and menus can move when the app is updated.

### Write your first prompt

<p class="course-time">3:16 in the video</p>

Start a new chat and ask for a short email draft:

```text
Draft a short email inviting the team to a meeting about Lyserno's showroom deliveries. Leave the date and time blank.
```

Click **Edit** on your first prompt and add this sentence at the end, with your own name in place of the brackets. Send the prompt again.

```text
Sign the email with my name, [your name].
```

Then continue with a new prompt in the same chat:

```text
Make it shorter and friendlier. Keep the date and time blank.
```

Check that the email got shorter, that the date and time are still blank and that your name is still there.

### Try dictation and voice mode

<p class="course-time">5:06 in the video</p>

Click the microphone and say this. Claude types your words into the chat box, so you can read them before you send.

```text
Write a short note to my team. Say they did a good job.
```

Then open voice mode and try the same question as in the video:

```text
How can I start a team meeting?
```

### Summarise a report

<p class="course-time">6:05 in the video</p>

[Download the Q3 2026 quarterly report](downloads/film-03/kvartalsrapport-q3-2026.pdf){ .md-button download="kvartalsrapport-q3-2026.pdf" }

1. Start a new chat and attach the report with the plus button.
2. Ask Claude to summarise it:

    ```text
    Summarise this Swedish report in English in five short bullet points for a colleague who missed the meeting.
    ```

3. Check the figures in the answer against the report. Look especially at the number of parcels and the share of on-time deliveries.
4. Ask for a document you can share:

    ```text
    Turn this summary into an editable one-page document titled 'Lyserno Q3 Brief'.
    ```

Open the result and try editing or downloading it, if your account has that feature.

??? note "Checkpoints for the report"
    Page 3 says that Lyserno shipped 2,490 parcels, of which 2,422 arrived on time. That's 97.3 percent, below the 98 percent target. September accounted for 36 of the quarter's 68 late deliveries. Also check that Claude doesn't claim to know things the report doesn't say.

Stay in the same chat while you improve the same task. Start a new chat when you change topic.
{ .course-takeaway }

## Working with Projects { #projects }

<p class="course-section-label">Episode 04 · Keep recurring work together</p>

<!-- video:film-04 -->

A chat suits a single, well-defined question. A project suits work where several tasks belong together, or where you come back to the same work with shared files and instructions.

The video shows the project view with a main conversation and threads. The main conversation can hand larger tasks to threads, which work on them and report back. The feature may look different or be missing on your account. [Read about projects in Anthropic's documentation](https://code.claude.com/docs/en/claude-projects).

### Prepare the files

[Download the starter folder with the quarterly reports](downloads/film-04/kvartalsrapporter-start.zip){ .md-button .md-button--primary download="kvartalsrapporter-start.zip" }

Unzip the file. The folder `Kvartalsrapporter` holds three PDFs in the subfolders `Q2` and `Q3`. To download them one by one, see [practice files](#practice-files). You add the Q3 2026 report later, just like in the video.

### Create the project

<p class="course-time">3:44 in the video</p>

1. Open **Projects** and click **New project**.
2. Name the project `Lyserno - Quarterly Delivery Review`.
3. Describe the work:

    ```text
    Prepare our showroom delivery review for each quarterly operations meeting.
    ```

4. Choose **Context → + → Upload folder**, pick the unzipped folder `Kvartalsrapporter` and click **Create project**.
5. Open the project settings with the gear icon. Add this under **Memory → Project instructions** and save:

    ```text
    Keep the quarterly slide decks visually consistent. Use the same colours, fonts and layout as the previous deck when one is available.
    ```

### Prepare the Q2 review

<p class="course-time">6:56 in the video</p>

Write in the project's main conversation:

```text
Prepare a five-slide deck for our Q2 operations meeting. Compare Q2 2026 with Q2 2025. Cover the headline result, shipment volume, monthly on-time delivery against the 98% target, reasons for delays, and two questions for the team to discuss.
```

Follow the work in the thread, if your project view has threads. When the deck is ready, check the figures against the reports and make sure the slides are easy to read.

Then open the thread under **Threads** and change the first discussion question on slide 5:

```text
The carrier will join our meeting. On slide 5, replace the first discussion question with: "Did our pickup schedule match the busiest days in June?"
```

### Come back next quarter

<p class="course-time">9:58 in the video</p>

[Download the Q3 2026 report](downloads/film-03/kvartalsrapport-q3-2026.pdf){ .md-button download="kvartalsrapport-q3-2026.pdf" }

Add the report to the `Q3` folder in the project's **Context**. Then ask for the next deck in the main conversation:

```text
The Q3 report is now in. Create a new five-slide deck for our Q3 operations meeting. Compare Q3 2026 with Q3 2025.
```

Compare the two decks. Did Claude follow the instruction about colours, fonts and layout? Then check the conclusion across both quarters:

```text
Looking at both presentations, how did our delivery performance change from Q2 to Q3 in 2026? Give me one takeaway for the next operations meeting.
```

??? note "Checkpoints for the quarterly reports"
    | Quarter | Parcels | On time | Late parcels |
    | --- | ---: | ---: | ---: |
    | Q2 2025 | 2,150 | 96.4% | 78 |
    | Q2 2026 | 2,340 | 97.9% | 48 |
    | Q3 2025 | 2,310 | 96.3% | 86 |
    | Q3 2026 | 2,490 | 97.3% | 68 |

    From Q2 to Q3 2026, volume rose from 2,340 to 2,490 parcels, while the on-time share fell from 97.9 to 97.3 percent. Both quarters were below the 98 percent target. If Claude gives a reason for one month's delays, check whether the report actually breaks the reasons down by month.

Put shared files and recurring instructions in the project. Check every new result, even when earlier ones were right.
{ .course-takeaway }

## Connect Claude to Microsoft 365 { #connectors }

<p class="course-section-label">Episode 05 · Connectors and Outlook</p>

<!-- video:film-05 -->

With a connector, Claude can, for example, find emails in Outlook. In the video, we connect Microsoft 365, find an email and reply in the same thread. To do exactly what the video shows, you need a test account where the connector and the tool for sending email are allowed. [Read about the Microsoft 365 connector](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365).

### Prepare the test email

<p class="course-time">1:51 in the video</p>

[Download the sample email "Faulty product"](downloads/film-05/faulty-product.txt){ .md-button download="faulty-product.txt" }

1. Send the sample email to an Outlook inbox you use for testing. Use the subject line `Faulty product` and make sure it arrives today, because the prompt in the video asks about today's emails.
2. Follow the video through **Plugins → Connectors → Show all → Microsoft 365**. Choose **Add** and sign in with the test account. If the connector is blocked, you can do the exercise without Outlook further down.

### Find the email and reply

<p class="course-time">3:44 in the video</p>

Start a new chat and copy the prompt from the video:

```text
What emails did I get in Outlook today? Give me a quick summary and flag anything that needs a reply.
```

Check that Claude finds `Faulty product` and that the summary is about the lamp that has stopped working. If you also want to follow the sending step, first make sure both the sender and the recipient are your own test accounts. This prompt can send a real email:

```text
Reply to that email. Keep it short and say we'll look into it today and get back to them by noon tomorrow.
```

Open **Sent** in Outlook and check that the reply is in the same thread. If you'd rather review a draft first, use the prompt below instead.

### Try it without sending anything

Open a new chat and attach the sample email. This works without the Outlook connector.

```text
Summarise the attached email and tell me if it needs a reply. Draft a short reply saying we'll look into it today and get back by noon tomorrow. Do not send anything.
```

A connector lets Claude act in your own account. Try it with a test account first, and ask for a draft when you want to read the reply before it goes out.
{ .course-takeaway }

## Use and Create Skills { #skills }

<p class="course-section-label">Episode 06 · Skills and plugins</p>

<!-- video:film-06 -->

A skill is a written description of how a task should be done. It lives in a folder, and the main file is called `SKILL.md`. At the top are the skill's name and a short description of what it does and when to use it. Claude first sees only the names and descriptions, and reads the rest when a task fits.

There are three ways to start a skill: Claude picks it by itself, you mention it in your prompt, or you type a slash and the skill's name. A skill can also be set up so that only you can start it.

### Add a ready-made skill

<p class="course-time">2:13 in the video</p>

1. Open **Plugins** and search for `internal-comms`, a skill from Anthropic for internal messages such as weekly updates and newsletters.
2. Open it. Under **Files**, you can see `SKILL.md` and an example file for each type of message.
3. Click **Add**.

### Write a team update with the skill

<p class="course-time">3:18 in the video</p>

[Download sample meeting notes](downloads/film-06/meeting-notes-double-scanning.txt){ .md-button download="meeting-notes-double-scanning.txt" }

The notes are in Swedish, like the ones in the video. Start a new chat and drag in the file. Type a slash, choose **internal-comms** in the list and ask for the update:

```text
Write a short weekly update for the logistics team based on these notes.
```

Open the steps above the answer and check that Claude loaded `internal-comms`. The update should follow the skill's template and be in English, even though the notes were in Swedish.

### Before you write your own

<p class="course-time">4:11 in the video</p>

- The content should come from you. An AI can help with wording and structure, but the rules should be your own way of working.
- Only write what Claude doesn't already know. Would Claude get it wrong without this line? If not, cut it.
- Don't make a skill for everything. If Claude already does the task well, a skill can make it worse.
- Use an instruction for what applies almost every time, and a skill for what is only needed now and then.
- Give each skill a clear name, and a description that doesn't look like any other skill's.

### Create a skill for customer replies

<p class="course-time">5:42 in the video</p>

In **Plugins**, choose **Add → Create a plugin**. Give it a name and a description that says what it does and when it fits. Open `SKILL.md` and replace the text with your own. This version has the same rules as the one in the video:

``` { .text .course-file title="SKILL.md" }
---
name: customer-replies
description: Short, friendly replies to Lyserno customers who report a faulty product.
---

- Confirm what happened in one sentence.
- Ask for the order number if it's missing.
- Explain that we'll look into the case once we have the order number.
- Write the reply as a draft. Only promise a new product or a refund if it has already been approved.
```

Save. The skill only holds rules Claude can't know. Claude already knows how to write a friendly email.

### Use the skill with Microsoft 365

<p class="course-time">6:54 in the video</p>

This step needs the connector and the test email from episode 5. Ask about today's emails, then ask for a draft without mentioning the skill:

```text
Draft a short reply to the customer who reported a faulty product. Do not send it.
```

Open the steps and check that Claude loaded `customer-replies` because the task fits its description. The draft should ask for the order number and promise nothing. In Outlook, the draft is saved in the customer's thread and isn't sent.

### Upload a skill someone else made

<p class="course-time">8:02 in the video</p>

[Download the Unslop skill](downloads/film-06/unslop/SKILL.md){ .md-button download="SKILL.md" }

This is the file from the video. Unslop has rules that remove typical AI phrasing from a text. It's a single `SKILL.md`, so you can open it in a text editor and read it before you upload it.

1. Open **Plugins** and choose **Add → Upload plugin**.
2. Drag in `SKILL.md`. The preview shows the name `unslop` and the description "Cut AI tells from any writing."
3. Click **Upload**.
4. Open **Files**. The app has put the skill in a plugin, and `SKILL.md` shows **Disable model invocation: true**.

You can upload a plugin or a skill you get from a colleague or from the internet the same way. Only upload the ones you trust, because Anthropic doesn't check what they do.

A skill with `disable-model-invocation: true` in `SKILL.md` can't be started by Claude, and Claude doesn't even see its description. You start it yourself with a slash and its name. That suits skills you only want to use when you decide.

### Start the skill with a slash

<p class="course-time">8:44 in the video</p>

Start a new chat. Type a slash, choose **unslop** in the list and paste the text below after it. If you only write the name without the slash, Claude can't find the skill.

```text
Rewrite this internal email in plain English.

Hi team,

As part of our ongoing efforts to improve the accuracy of our stock records, we will be carrying out a stock count in the showroom on Thursday. In order to give the team enough time to complete the count, the showroom will open at 11 a.m. instead of 9 a.m.

It is important to note that all items waiting to be returned should be moved to the back room by 4 p.m. on Wednesday. Please leave the return labels attached so that we can identify the items later.

Emma will send out the stock count sheet on Wednesday afternoon. If the number on the sheet does not match what you count, record both numbers and let Emma know before noon on Thursday.

Thank you for your continued cooperation.
```

Open the steps above the answer and check that Claude loaded `unslop`.

??? note "Checkpoints for the email"
    The new email should be shorter and more direct, and every fact should still be there: the stock count on Thursday, the showroom opening at 11 a.m. instead of 9 a.m., returns in the back room by 4 p.m. on Wednesday with the labels left on, and differences reported to Emma before noon on Thursday. Phrases like "It is important to note that" and "In order to" should be gone.

Write down the routines and experience that only you and your colleagues have. That's where a skill helps the most.
{ .course-takeaway }

## Schedule Tasks and Review the Results { #scheduled-tasks }

<p class="course-section-label">Episode 07 · Scheduled tasks and tips</p>

<!-- video:film-07 -->

A scheduled task runs the same instructions at set times, without you starting them. In the video, a task checks Outlook every morning at eight for customer emails about faulty products. It uses the Microsoft 365 connector from episode 5. If you don't see **Scheduled** in the menu, the feature may not be available on your account.

### Create the task

<p class="course-time">0:58 in the video</p>

1. Click **Scheduled** in the menu on the left, then **New task** and **Set up manually**.
2. Name the task `Morning Product Complaints` and paste the instructions. If you're not in Sweden, change "Stockholm time" to your own time zone.

    ```text
    Check my Outlook inbox for customer emails about faulty products received since 6 p.m. yesterday, Stockholm time. Briefly summarize only those emails and flag anything that needs a reply. Do not send or change any emails.
    ```

3. Choose the permissions. With **Manual**, Claude asks before using new tools. With **Auto**, the task runs without asking. With **Skip all approvals**, Claude never stops, not even for unsafe actions. The video keeps **Auto**. Nobody is at the computer to approve anything, so the instructions say that no emails may be sent or changed.
4. Leave the model on **Default model**.

### Choose when it runs

<p class="course-time">1:48 in the video</p>

1. Under **Trigger**, choose **Schedule**, then **Daily** and the time 8:00. The instructions only cover emails since the evening before, so with **Weekdays**, the weekend's emails would be missed.
2. Under **Advanced settings**, leave **Require this computer** off. The task then runs in the cloud, and your computer doesn't need to be on.
3. Check that **Microsoft 365** is listed under **Connectors**. Under **Notifications**, choose whether you want to hear when the task is done.
4. Click **Create**.

Tasks set on the hour can start a few minutes late. If the time matters, pick a time just before.

### Test it and read the result

<p class="course-time">3:18 in the video</p>

Under the three dots on the task's card, choose **Run now**. Open the task when it's done. Under **History**, the test run is marked **Manual**.

??? note "Checkpoints for the first runs"
    The answer should only cover emails that arrived after the time in the instructions. If the test email from episode 5 arrived after that time, the task should find it. In the video, it had arrived before 6 p.m. the day before, so the run found nothing. Check in Outlook that nothing was sent, moved or changed. Read the first few scheduled runs too, and check that the task looks where and when you meant it to.

### Tips for working with Claude

<p class="course-time">4:03 in the video</p>

The video ends with six tips. When an answer goes wrong, it's rarely the model that falls short. More often, Claude hasn't been told what you want to achieve, or doesn't have the material it needs.

1. **Say what the goal is.** The clearer the goal, the easier it is for Claude to reach it, and for you to judge the result. For things like an email, say who will read it, what form it should take and what has already been decided.
2. **Give the right material.** The right information, in the right amount, at the right time. Start with what's needed and add more if the answer is missing something. Too much at once can make the answers worse.
3. **Let Claude ask questions.** It helps when you know the goal but not the way there, and it catches what you forgot to mention. Before Claude starts, ask:

    ```text
    Do you have any questions for me? Is there anything I've forgotten to think about?
    ```

4. **Steer along the way.** Take a larger task in parts and look at each part before you move on. Then you can correct the course while it's still easy.
5. **When you get stuck,** say exactly what should change and what should stay. If it worked before but doesn't anymore, start a new chat and bring the goal, the material and what you've learned. If that's not enough, raise the effort first, then switch to a bigger model.
6. **Judge what you get back.** Asking whether something is perfect almost always gets you suggestions, and following them all can put you in a loop. Ask for an assessment instead:

    ```text
    How good is this? Is it good enough for what I'll use it for? What improvements would you suggest?
    ```

    Always read what you'll use, and check numbers, names and dates against the source.

Start with tasks that come back regularly and where a mistake doesn't cost much. When a task works well in a chat, you can schedule it.
{ .course-takeaway }

## Practice files { #practice-files }

All the material in one place. Choose the starter folder if you want the folder structure from the projects episode. Every report can also be downloaded as a separate PDF.

| File | Use |
| --- | --- |
| [Quarterly reports, starter folder, ZIP](downloads/film-04/kvartalsrapporter-start.zip) | Unzip and use when you create the project in episode 4. |
| [Quarterly report Q2 2025, PDF](downloads/film-04/kvartalsrapport-q2-2025.pdf) | Comparison for Q2. Included in the starter folder. |
| [Quarterly report Q2 2026, PDF](downloads/film-04/kvartalsrapport-q2-2026.pdf) | Source for the Q2 deck. Included in the starter folder. |
| [Quarterly report Q3 2025, PDF](downloads/film-04/kvartalsrapport-q3-2025.pdf) | Comparison for Q3. Included in the starter folder. |
| [Quarterly report Q3 2026, PDF](downloads/film-03/kvartalsrapport-q3-2026.pdf) | The report you summarise in episode 3. Add it separately in the projects exercise in episode 4. |
| [Test email "Faulty product", TXT](downloads/film-05/faulty-product.txt) | For the Outlook exercise, or attach it in a chat, in episode 5. Also used in episodes 6 and 7. |
| [Meeting notes, TXT](downloads/film-06/meeting-notes-double-scanning.txt) | Notes in Swedish for the team update in episode 6. |
| [Unslop skill, SKILL.md](downloads/film-06/unslop/SKILL.md) | The skill you upload under Plugins in episode 6. |

The reports and notes are in Swedish, as in the videos. Claude can read them and answer in English.

<div class="course-closing" markdown="1">

### Try it with your own task

The best way to learn is to try it yourself. Pick something small from your work that comes back regularly and where a mistake doesn't cost much. Describe the goal, add the material you're allowed to use and decide how you'll check the result. Then improve the answer in the conversation.

[Back to the start](#claude-app-fundamentals)

</div>

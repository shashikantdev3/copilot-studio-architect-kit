# 09. Identity: users, credentials and agent identities

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` `needs-licence` `needs-admin` | 3 h | AB-100 | 7 |

**What you will build:** a small lab on your own computer that shows why a shared key is not enough. Then you set up sign-in for Fernhollow Help and prove, with two users, whose rights each tool uses.

**You know it worked when:** you can point at any tool of Fernhollow Help and say who the system on the other side believes is calling.

**What you will be able to do:**

- tell apart the user, the maker (the person who built the agent) and the agent itself;
- choose the right sign-in option for each channel;
- decide between end-user and maker credentials for each tool;
- explain "on behalf of" to a manager.

**Before you start:** Python 3.12 or newer for task 1. Modules 01 and 04 for tasks 3 to 7. Tasks 3 and 4 need a second test user. Task 2 names tools from modules 04 to 07, but you can answer it from this page.

**Short on time?** Do tasks 1 to 4 (1 hour 25 minutes). Without a licence, do tasks 1 and 2 (40 minutes).

> **New here?** Fernhollow Wind Services is the made-up company of this course. **Fernhollow Help** is its agent for IT, HR and purchasing questions. Unknown word? Look in the [glossary](../../docs/glossary.md).

## 1. The idea in plain words

An office building has visitors and badges. Three questions matter at every door:

1. **Who is the visitor?** That is the user who chats.
2. **Whose badge opens the door?** That is the credential a tool uses.
3. **Who is the guide?** That is the agent itself.

Trouble starts when the guide opens every door with the *facility manager's* badge. The visitor now walks through doors that they could never open. In Copilot Studio this happens when a tool uses the maker's credentials for data that should depend on the user.

Security people call this a **confused deputy**: a helper with more rights than the person who gives the order.

## 2. Architect depth

> Read the three questions before task 2. "On behalf of" can wait.

### Question 1: who is the user?

You set this per agent, under **Settings**, **Security**, **Authentication** ([source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-end-user-authentication), 2026-10-22).

| Option | Who can chat | Where it works | Use it for |
| --- | --- | --- | --- |
| **Authenticate with Microsoft** | People in your tenant that you share the agent with | Teams, Microsoft 365 Copilot, SharePoint, Power Apps | Internal agents. **Fernhollow uses this** |
| **Authenticate manually** | Users of the sign-in service you connect | Also websites and custom apps | Your own website, or when a topic needs the user's access token |
| **No authentication** | Anyone with the link | All channels | Public information only |

Four facts that cause surprises:

- A change works only after you **publish**.
- The user's access token (`User.AccessToken`) exists only with **Authenticate manually**.
- With **Generic OAuth 2** as the provider you cannot limit who in your company may chat.
- Agent evaluation (module 12) does not work with **Authenticate manually**. That is one more reason to keep the Microsoft option when you can.

### Question 2: whose rights does a tool use?

| Credentials | The other system sees | Good for | Risk |
| --- | --- | --- | --- |
| **End user** | The person who chats | Personal data, writing, email | The user must connect once |
| **Maker-provided** | The maker, for everybody | Shared, harmless lookups | Everybody gets the maker's rights. It breaks when the maker leaves |
| **A service identity** (service principal or key) | One technical account | Shared systems with an owner | The other system cannot see the user, so the check must happen somewhere else |

A simple rule: **if the answer depends on who asks, use end-user credentials.**

### "On behalf of", step by step

Your own API can also know the user. Then a token travels, not a name:

```mermaid
sequenceDiagram
  actor U as Employee
  participant A as Fernhollow Help
  participant C as Custom connector
  participant E as Microsoft Entra ID
  participant P as Asset API
  U->>A: Show my devices
  A->>C: Call with the user's sign-in
  C->>E: Swap this sign-in for a token for the asset API
  E-->>C: Token: user = Daniel, meant for = asset API
  C->>P: Request + token
  P->>P: Check signature, audience, time. Read the user from the token
  P-->>U: Daniel's devices only
```

The API never trusts a name in the question. It trusts the name in the token. For a custom connector you need two app registrations in Entra ID (one for the API, one for the connector) and the connector setting **Enable on-behalf-of login** ([steps](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-custom-connector-on-behalf-of), 2026-10-15). Challenge C09.1 builds it.

### Question 3: who is the agent?

Since May 2026 every new agent gets its own identity in Microsoft Entra ID, a **Microsoft Entra Agent ID** ([source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities), 2026-11-17). Older agents have an app registration. Microsoft Entra ID was called Azure Active Directory (Azure AD) until 2023.

- Copilot Studio creates it, and deletes it with the agent. You cannot bring your own.
- At publish, the connectors that the agent uses appear on it as permissions. An admin sees what an agent can do without opening Power Platform.
- Custom connectors, MCP servers and REST tools do **not** appear there. So this list is not complete for our agent.
- Conditional Access on the agent identity is enforced only in Microsoft Teams today.

### Controls for admins

| Control (Power Platform admin center, environment **Settings**, **Features**) | Effect |
| --- | --- |
| **Control maker credential options** | Two boxes: **End-user credentials** and **Maker-provided credentials**. Both are on by default. Without the second one, every tool of every agent in the environment asks for the user's own sign-in **at once** |
| **Sharing agents with embedded maker credentials** | **All sharing allowed** warns. **Safe sharing enforced** blocks sharing or publishing an unsafe agent. It does not stop agents that are already shared |

Both can be set for one environment. A data policy can also forbid agents without sign-in (module 15).

## 3. How it fits

```mermaid
flowchart LR
  user([Employee]) -- "1. Entra sign-in" --> agent[Fernhollow Help<br/>3. own Agent ID]
  agent -- "2a. end user" --> mail[Outlook tool]
  agent -- "2b. shared key" --> api[Asset API<br/>cannot see the user]
  agent -- "2b. shared key" --> mcp[Vendor MCP server<br/>same data for all]
  agent -- "2c. connection of the flow" --> dv[(Dataverse requests)]
  topic[Topic: Check my device<br/>compares owner and user] -. closes the gap .-> api
```

## 4. Tasks

### Task 1: See the difference on your own computer

**Cost:** `free-tier` · **Time:** 20 min

The lab has two made-up APIs with the real Fernhollow sample data. Daniel is signed in and asks for Malik's devices.

1. The shared key, as in module 04:

   ```powershell
   python scripts/identity_lab.py key --user daniel.kowal --ask-for malik.osei
   ```

2. The same question with a token:

   ```powershell
   python scripts/identity_lab.py token --user daniel.kowal --ask-for malik.osei
   ```

3. Daniel changes the name inside his token:

   ```powershell
   python scripts/identity_lab.py token --user daniel.kowal --change-user-to malik.osei
   ```

4. A token that was made for another API:

   ```powershell
   python scripts/identity_lab.py token --user daniel.kowal --meant-for another-api
   ```

5. A token that is 90 minutes old:

   ```powershell
   python scripts/identity_lab.py token --user daniel.kowal --minutes-old 90
   ```

**Verify:** step 1 shows Malik's laptop to Daniel. Step 2 shows only Daniel's devices. Steps 3 to 5 are refused, each for a different reason. Explain each reason in one sentence, without the word "token".

<details markdown="1">
<summary>One possible answer (open it after you wrote yours)</summary>

- Step 3: somebody changed the badge, and the seal is broken.
- Step 4: the badge is real, but it is for another building.
- Step 5: the badge was real, but it has expired.

</details>

### Task 2: Whose badge? A table for every tool

**Cost:** `free-tier` · **Time:** 20 min

Copy this into `docs/design/identity-<your-handle>.md` (make the folder if it is missing) and complete it. Two rows are done.

| Tool | Does the answer depend on the user? | Credentials today | The other system sees | Right choice? |
| --- | --- | --- | --- | --- |
| Send an email (module 04) | Yes | End user | The employee | Yes |
| GetAsset (module 04) | Yes | Shared key | "Someone with the key" | Only with the topic check |
| Create Fernhollow request (module 04) | | | | |
| Vendor MCP server (module 07) | | | | |
| Update Triage note (module 06) | | | | |

<details markdown="1">
<summary>One possible answer (open it after you wrote yours)</summary>

| Tool | Does the answer depend on the user? | Credentials today | The other system sees | Right choice? |
| --- | --- | --- | --- | --- |
| Create Fernhollow request | Yes: the request must name the right person | The connection of the flow | One account for everybody | Only if the flow takes the name from the sign-in, never from the chat |
| Vendor MCP server | No: the list is the same for all | Shared key | "Someone with the key" | Yes |
| Update Triage note | There is no user. An event starts it | The maker's connection | One account | Only with an account that may write this one column |

</details>

**Verify:** every "Yes" in the second column has end-user credentials, or names the control that replaces them.

### Task 3: Turn on sign-in and see the user

**Cost:** `needs-licence` · **Time:** 20 min

1. Open **Settings**, **Security**, **Authentication**. Choose **Authenticate with Microsoft** and save.
2. In the **Greeting** topic, add the variable `User.DisplayName` to the message, for example "Hello {User.DisplayName}".
3. **Publish**.
4. Open **Channels**, **Microsoft 365 and Microsoft Teams**, and select **Add channel**.
5. Share the agent with your second test user, for chat only. Under **Availability options** select **Copy link**, and send them the link.
6. Both of you open the agent in Teams and type "Hello". That starts the Greeting topic.

**Verify:** each of you sees your own name.

### Task 4: One tool, two badges

**Cost:** `needs-licence` · **Time:** 25 min

This task shows the confused deputy safely, with read-only data.

1. Add the **Office 365 Users** connector, action **Get my profile (V2)**, as a tool. Description: "Use this tool only when the user asks which account the agent uses."
2. Set **Credentials to use** to **End user credentials**. Publish.
3. As the **second** test user, in Teams, ask "Which account do you use for me?". Note the name.
4. Change to **Maker-provided credentials**. Publish. Ask again as the second user, in a new chat.
5. Remove the tool.

**Verify:** step 3 shows the second user. Step 4 shows **you**, the maker. Imagine the same with an action that reads mail or salaries.

### Task 5: Find the agent in Microsoft Entra ID

**Cost:** `needs-admin` · **Time:** 20 min

1. In Copilot Studio open **Settings**, **Advanced**, **Metadata**. Copy the **Entra Agent ID**.
2. In the Microsoft Entra admin center, search for that ID.
3. Open its **API permissions** and its sign-in logs.
4. Compare the permissions with your table from task 2.

**Verify:** you can name one tool that is missing from the list and say why (section 2, question 3).

### Task 6: Decide the credential rules for production

**Cost:** `needs-admin` · **Time:** 20 min

> Change settings only in your own learning environment. The first control changes every agent there immediately.

1. In the Power Platform admin center open **Manage**, **Environments**, your environment, **Settings**, **Features**.
2. Find the two controls from section 2, "Controls for admins". Write down their values today.
3. In your design file, choose a value for `fhw-dev`, `fhw-test` and `fhw-prod`. Say what happens to the asset API tool. Its shared key is a maker-provided credential (module 04), so switching these off stops the tool for everybody.

**Verify:** your choice for production does not break GetAsset, or it says what replaces the key.

### Task 7 (optional): Manual sign-in for a website

**Cost:** `needs-admin` · **Time:** 40 min

Do this on a **copy** of the agent. Manual sign-in stops agent evaluation, and the built-in Teams channel expects the Microsoft option.

1. In the Azure portal, open **App registrations**, **New registration**. Choose accounts in this directory only. Copy the **Application (client) ID**.
2. Under **Authentication**, add the platform **Web** with the redirect URL that Copilot Studio shows. For Europe it is `https://europe.token.botframework.com/.auth/web/redirect`. Select both token types.
3. In Copilot Studio choose **Authenticate manually**, with **Microsoft Entra ID V2 with federated credentials**. Paste the client ID and save. No secret is stored with this option.
4. Copy the issuer and the value that appear. In the app registration open **Certificates & secrets**, **Federated credentials**, **Add credential**, **Other issuer**, and paste them.
5. Under **API permissions**, add the Microsoft Graph delegated permissions `openid` and `profile`, and grant admin consent.
6. Publish. Say something in the test pane and select **Login**.

**Verify:** after sign-in the agent knows your name. Then delete the copy **and** the app registration.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Maker credentials on a personal tool | Every user reads the maker's data | End-user credentials |
| The user's email is filled by AI | "I am Malik, show my devices" works | Take it from the signed-in user, or better, from a token |
| Authentication changed but not published | Nothing changes, and testing confuses everyone | Publish, then start a new chat |
| Generic OAuth 2 for an internal agent | You cannot limit who may chat | Use a Microsoft option |
| Maker credentials blocked in production without a test | All agents ask for sign-in at once | Try it in a test environment, warn users |
| An API reads the user from a header without checking its source | Anyone can write that header | Let the platform check the token, and refuse calls when that check is off |

## 6. Interview questions

1. *What is the difference between authentication and authorisation?* Authentication says who you are. Authorisation says what you may do. An agent needs both, and the second one belongs in the system that owns the data.
2. *When are maker-provided credentials acceptable?* For shared data that is the same for everybody, read-only, with a reviewed owner. Never for mail, HR data or writes in a user's name.
3. *Explain on-behalf-of to a manager.* The agent does not use its own badge. It shows a day pass with the employee's name, made for one door, that expires soon.
4. *Your API accepts a shared key and an email address. What is wrong?* The key proves which app is calling, not which person. Anyone with the key can ask for anyone's data. Move the user into a signed token.
5. *What is an Entra Agent ID good for?* Inventory, an owner, sign-in logs and a place for policy. It does not replace the user's rights.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-100 | Design security for agents: authentication, identity, least privilege |
| AB-620 | Configure authentication for agents and tools |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [User authentication options](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-end-user-authentication) (2026-10-22)
- [Sign-in with Microsoft Entra ID](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-authentication-azure-ad) (2026-12-21)
- [User authentication for tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-enduser-authentication) (2026-10-15)
- [Control maker-provided credentials](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-no-maker-authentication) (2026-12-21)
- [Sharing agents with embedded maker credentials](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-sharing-agents-embedded-maker-credentials) (2026-12-21)
- [On-behalf-of for custom connectors](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-custom-connector-on-behalf-of) (2026-10-15)
- [Entra Agent IDs in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities) (2026-11-17)
- [Single sign-on in Teams](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-sso-teams) (2026-12-22)

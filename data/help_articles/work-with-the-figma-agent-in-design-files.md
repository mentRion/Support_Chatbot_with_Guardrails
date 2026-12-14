# Work with the Figma agent in design files – Figma Learn - Help Center

Who can use this feature

[Starter](https://www.figma.com/pricing/), [Professional](https://www.figma.com/pricing/), [Education (not K-12)](https://help.figma.com/hc/en-us/articles/360041061214), [Organization](https://www.figma.com/pricing/), and [Enterprise](https://www.figma.com/pricing/) plans

In Figma Design, you can collaborate with an agent to generate and remix designs, automate busywork, and get design feedback.

To get started, select any layer on the canvas and click  **Agents** to open the on-canvas prompt box, or use the keyboard shortcut `Cmd` or `Ctrl` + `Enter`. Click  **Dictate** to speak your prompt, or start typing and press  **Send** to run it.

You can also click  **Agents** in the left navigation bar of a design file to chat with the agent in a persistent sidebar.

**Tip**: You can turn off on-canvas prompting by clicking  **Main menu** > **Preferences** > **Show Agents on canvas**.

## Work with the agent

Here's a quick overview of how to use the agent in Figma Design.

**Note**: Your seat and file access determine how you interact with the agent:

- Users with Full seats and edit access to a file can chat with the agent and ask it to make edits
- Users with View, Dev, or Collab seats—or view-only access—can chat with the agent without making edits to the file
- Anyone can chat with the agent and ask it to make edits in their **Draft** files

### Add context to your prompts

Help the agent create more relevant results by adding designs, images, files, skills, and information from connected apps as context.

Click  and then **Attach Figma files**. From the modal, paste a design URL, add multiple designs, or drag or paste images and files. You can also paste frames and images directly into the chat.

### **Run multiple prompts at once**

Speed up your workflow by running multiple prompts in parallel. Start a prompt on one frame, then move to the next—you don't have to wait for the first to finish.

Each running prompt shows an animated loading indicator on the canvas. Click it to open a chat window showing what the agent is working on, the steps it has completed, and the result when it's done. The chat window supports back-and-forth interactions so you can keep riffing as you go.

### **Navigate your chats**

Click  **Agents** in the left navigation bar to open the chat sidebar and see all your chats in one place. The sidebar shows each chat sorted by recency, with a preview of the last message.

- Click  **New chat** at the top of the chat window to start a new conversation.
- From within a conversation, click  **Back** to see all your chats in the file.

### **Connect a library**

Connect any library available in the design file to the chat to generate results that match your team's components, styles, and variables.

Click  in the prompt box, then select **Libraries** to connect a library. You can reference specific components or let Figma infer the best options.

### **Reference design system elements**

With a library connected, type `@` to reference specific components, variables, and styles directly in your prompts.

This helps the agent use your design system more effectively to create high-quality outputs.

### **Undo changes**

Click  **Undo** in the chat to revert the most recent change.

**Tip**: If you want to do a side-by-side comparison before hitting undo, first duplicate the AI-updated version so you have a copy of it, then undo the changes on the original.

### **Ask the agent questions about using Figma Design**

You can ask how-to questions directly in the chat—for example, "How do I use auto layout?" or "What's the difference between variables and styles?"

The agent draws from Figma's Help Center to give you accurate, up-to-date answers.

### Open the agent in a separate window in the desktop app

In the Figma desktop app, click  **Pop out Agents panel** at the top of the sidebar to open the chat in a separate window.

### Use the agent in your design workflows

Check out the [Use AI in your design workflows collection](https://help.figma.com/hc/en-us/sections/41296947580311-Use-AI-in-your-design-workflows) for practical guides on how to:

- [Move work forwards by cutting down busywork, exploring ideas, and getting sharper feedback](https://help.figma.com/hc/en-us/articles/41159758306583-AI-workflows-collection-Introduction-A-product-designer-s-guide-to-the-Figma-agent)
- [Add visual expression with shaders and motion](https://help.figma.com/hc/en-us/articles/41159762427927-AI-workflows-collection-Introduction-Use-AI-to-add-expression-to-your-designs-in-Figma)
- [Build plugins, skills, and improve your design system](https://help.figma.com/hc/en-us/articles/41159707643927-AI-workflows-collection-Introduction-Building-systems-for-your-team)

## Currently supported features

**Dev Mode access:** Dev seats can chat without changing the design; Full seats can also ask the agent to make edits. Dev Mode isn’t available on Starter plans or with View or Collab seats.

**Note**: Some features in this table require a paid plan and aren't available on the free Starter plan.

| Feature | Currently supported | Examples |
| --- | --- | --- |
| [**Use skills**](https://help.figma.com/hc/en-us/articles/40283639496599) | ✓ | Turn your team's workflows, conventions, and preferences into shareable skills that can be run on demand |
| [**Use MCP connectors**](https://help.figma.com/hc/en-us/articles/35440096186007) | ✓ | The agent can connect to external tools via the Model Context Protocol (MCP), allowing you to pull context into your designs and write back to external sources |
| [**Search the web**](https://help.figma.com/hc/en-us/articles/39715554287255) | ✓ | Look up documentation, search the web, answer real-world factual questions  **Note:** Web search requires a [Professional](https://www.figma.com/pricing/), [Education (not K-12)](https://help.figma.com/hc/en-us/articles/360041061214), [Organization](https://www.figma.com/pricing/), or [Enterprise](https://www.figma.com/pricing/) plan and edit access to the file. |
| [**Create code layers**](https://help.figma.com/hc/en-us/articles/44193259600535) | ✓ | Create interactive prototypes backed by running code that sit directly on the canvas. |
| [**Create shaders and advanced visual effects**](https://help.figma.com/hc/en-us/articles/41147702210071) | ✓ | Apply glass or frosted effects, control refraction, depth, or backdrop blur |
| [**Generate plugins**](https://help.figma.com/hc/en-us/articles/41147702210071) | ✓ | Create bespoke plugins like a device variant generator, 3D wireframe generator, soundbar visualizer, icon restyler |
| [**Add motion and animation**](https://help.figma.com/hc/en-us/articles/41274629073303) | ✓ | Animate elements, gradients, or hover states; define timing or easing |
| [**Attach files to prompts**](https://help.figma.com/hc/en-us/articles/31304529835671) | ✓ | Attach Figma files, images, video, text, and code files |
| **0 → 1 generation** | ✓ | Generate new screens or layouts from a prompt to explore new visual directions, create initial concepts based on existing context, and apply your design system to ideas |
| **Edit layout** | ✓ | Adjust spacing and alignment, convert layouts across screen sizes, apply auto layout, restructure sections |
| **Edit component instances** | ✓ | Assign component properties, switch variants, override text, images, size, visibility, and layout properties |
| [**Use styles**](https://help.figma.com/hc/en-us/articles/360039238753) | ✓ | Apply existing text, color, effect, and grid styles from the file or connected libraries |
| [**Use variables**](https://help.figma.com/hc/en-us/articles/27882809912471) | ✓ | Apply variables, switch modes, update variable-bound properties |
| [**Generate and edit content in bulk**](https://help.figma.com/hc/en-us/articles/24004868368919-Rewrite-translate-and-shorten-text-with-AI) | ✓ | Select multiple objects and populate realistic data, rewrite or translate copy, or replace placeholder images |
| [**Create and edit images**](https://help.figma.com/hc/en-us/articles/24004542669463-Make-or-edit-an-image-with-AI) | ✓ | Generate images, remove backgrounds, boost resolution, expand existing images, isolate and erase objects, |
| [**Convert static images to vector layers**](https://help.figma.com/hc/en-us/articles/38031452710807-Convert-static-images-to-vector-layers) | ✓ | Turn static images, such as hand-drawn symbols, lettering, photos, and illustrations, into editable vector layers |
| [**Rename layers**](https://help.figma.com/hc/en-us/articles/24004711129879-Rename-layers-with-AI) | ✓ | Give your layers contextual names to help organize your files |
| **Search libraries** | ✓ | Search for relevant components, suggest reusable components from enabled libraries |
| **Review comments** | ✓ | Summarize, sort, and take action on comments in the design file |
| **Provide design feedback** | ✓ | Get accessibility feedback, run a design critique from the perspective of different personas (like new users, or a VP of Product), suggest opportunities to improve conversion |
| **Edit images** | ✓ | Remove background, generate changes from existing images |
| **Author design system components, styles and variables** | ✓ | Apply changes to main components, update parent variants, sync or overwrite design system components |
| **Figma file actions** | ✓ | Add comments, modify file-level metadata, perform non-canvas file actions |
| **Search files** | ✓ | Search for other files—and paste in their contents—without leaving the current file |
| **Select objects on the canvas** | ✓ | Select layers, modify selections, issue commands like “select all primary buttons” |
| **Understand designs in** [**Dev Mode**](https://help.figma.com/hc/en-us/articles/15023124644247) | ✓ | Ask about component interactions or identify layers that could use existing variables |
| **Get implementation guidance in** [**Dev Mode**](https://help.figma.com/hc/en-us/articles/15023124644247) | ✓ | Ask how to implement a design with CSS grid or flexbox, or request a React code snippet |
| **Compare design versions in** [**Dev Mode**](https://help.figma.com/hc/en-us/articles/15023124644247) | ✓ | Compare versions of components or designs using a visual diff or a list of changes in the chat |
| **Prepare assets for export** | ✓ | Generate links to save icon components as SVGs, or generate CSS for variables |
| [**Prototyping and interactions**](/hc/en-us/articles/24004778051479) | ✓ | Connect frames into prototype flows, edit existing interactions, create interactive component sets, and apply easing and timing variables |
| **Vector editing and Draw tools** | Coming soon | Create or edit vector illustrations, icons, paths, points, shapes, or boolean operations |
| **Create icons** | Coming soon | Generate icons, modify icon geometry, create icon sets |
| **Use slots** | Coming soon | Directly manipulate or reason about component slots |
| **Export assets** | X | Export assets on your behalf. The agent can generate download links for you to save assets yourself. |
| **Create diagrams and data visualizations** | X You can create diagrams and visualizations using [Figma AI in FigJam](https://help.figma.com/hc/en-us/articles/18706554628119-Make-boards-and-diagrams-with-FigJam-AI#h_01HE3J9MEQHF25VFG82GJECP4Y) | Create bar charts, Sankey diagrams, or other data-driven diagrams |
| **Contact Figma or get support** | X | Contact a product support specialist, [open a support ticket](https://help.figma.com/hc/en-us/requests/new), submit a bug |

## Frequently asked questions

### How many AI credits does it cost to use this feature?

The number of credits used by the agent changes based on the complexity of the task. [Learn more about how AI credits work.](https://help.figma.com/hc/en-us/articles/33459875669015)

### What’s the difference between the agent in Figma Design and Figma Make?

The agent in Figma Design helps you work in design files and uses all the design and AI tools available in the product.

Figma Make helps you generate interactive apps and prototypes and publish them to the web.

### What’s the difference between the agent and the other AI tools in Figma Design?

The agent can *use* the existing AI tools in Figma Design—like **Rename layers**, **Replace content**, and **Make image—**to apply one-off changes or make bulk edits. [Learn more about AI tools in design files.](https://help.figma.com/hc/en-us/articles/23870272542231)

### What's the difference between the agent in Figma Design and using the 'write to canvas' MCP tool?

The AI agent in Figma Design lets you work directly in your Figma files to generate and remix designs, automate busywork, and get design feedback.

The write to canvas MCP tool is part of Figma's MCP server, and lets you work with external AI coding agents—like Claude Code, Codex, GitHub Copilot, Cursor—to write into a Figma file using the Plugin API.

Think of the Figma MCP server's write to canvas tool as a way to bring design content from your codebase or other external AI projects into Figma. You can then use the agent in Figma Design to explore and improve that content on the canvas.

### What if the agent makes a change I don't want?

You can always undo any changes the agent makes. It is designed to support your craft—you remain in control of all design decisions.

### Can I use the agent on mobile or in other Figma products?

The agent is currently only available in Figma Design from the desktop app or web browser.

### Can I stop a prompt that’s running?

Yes. Click  **Stop** in the chat box to end the current task.

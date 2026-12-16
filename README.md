# CS-340: Client-Server Development

An interactive animal rescue dashboard built with Python, MongoDB, and Dash. Features a reusable CRUD module, dynamic database filtering, interactive data tables, breed distribution charts, and geolocation mapping.

## Maintainable, Readable, and Adaptable Programs

One of my biggest takeaways from this course was seeing the benefits of writing reusable code. When I first created the CRUD Python module, I knew it would eventually be used to connect an interactive dashboard to the database. However, it was not until I started building the interface that I really appreciated having that functionality already established. Instead of rewriting the database operations, I could simply import the module and focus my attention on the dashboard itself.

I try to make my programs easier to maintain by separating responsibilities, using descriptive names, organizing code into methods, and including comments where they provide meaningful context. Input validation and exception handling are also important because they help account for situations where a program may not behave as expected.

What I particularly like about the CRUD module is that its usefulness extends beyond this assignment. With some adjustments to the database and collection configuration, I could reuse it in other applications that require MongoDB access. One example would be an inventory management application, where users need to create, retrieve, update, and delete records. Having that functionality separated from the user interface would also make it easier to modify either part of the application without having to rewrite everything.

## Approaching Problems as a Computer Scientist

When approaching a problem, I find it helpful to break it down into smaller, more manageable tasks. For the Grazioso Salvare dashboard, this meant establishing the database, developing the CRUD module, building the interface, and testing how each component worked before bringing everything together.

What made this project different from previous assignments was how much consideration I had to give to the needs of the end user. In many of my previous courses, my primary focus was getting the code to function correctly. With this project, I also had to consider how someone would interact with the application, what information would be most useful to them, and how that information should be presented. I found myself making adjustments to the dashboard even after it was functional because I wanted it to be easier to navigate and understand.

For future database projects, I would begin by identifying the client's needs and understanding how they intend to use their data. This would help guide decisions about database structure, indexing, query design, and how the information is ultimately presented. I would also continue testing individual components throughout development rather than waiting until the entire application is complete.

## What Computer Scientists Do and Why It Matters

I think one of the most interesting aspects of computer science is the opportunity to solve problems across so many different industries. It is not just about writing code but understanding the challenges people face and finding ways to use technology to make their work easier.

In the case of Grazioso Salvare, the company already had access to valuable animal shelter data. The challenge was making that information easier to navigate and use. By developing an interactive dashboard, I was able to turn thousands of individual records into something that could help the company identify potential rescue dogs more efficiently. Rather than spending time manually searching through records, employees could spend more time evaluating candidates and focusing on their training programs.

Coming from a background in property management, I have experienced how much of a difference a well-designed application can make in someone's daily work. That perspective is something I hope to carry with me as I continue my career in technology. I want to develop applications that not only function correctly but also serve a meaningful purpose for the people using them.

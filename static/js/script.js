// -----------------------------------
// PROFILE VIEWER SCRIPT
// Handles dynamic fetching and display of profile data
// -----------------------------------

const select = document.getElementById("category-select"); // Category dropdown
const treeview = document.getElementById("treeview");      // Container for results

// Initially hide the treeview container
treeview.style.display = "none";

// Event listener: triggered when the user changes the selection
select.addEventListener("change", async () => {
  const category = select.value;

  // Clear previous content
  treeview.innerHTML = "";

  // Hide treeview if no category selected
  if (!category) {
    treeview.style.display = "none";
    return;
  }

  try {
    // Fetch data from the server based on the selected category
    const res = await fetch(`/get_data/${category}`);
    const data = await res.json();

    // Create the main list
    const ul = document.createElement("ul");

    // Handle 'skills' differently since it’s just an array of strings
    if (category === "skills") {
      data.forEach(skill => {
        const li = document.createElement("li");
        li.textContent = skill;
        ul.appendChild(li);
      });
    } else {
      // For experience, education, or other objects
      data.forEach(item => {
        const li = document.createElement("li");

        // Set main title (experience title, education degree, or project name)
        if (category === "experience") li.textContent = item.title;
        else if (category === "education") li.textContent = item.degree;
        else li.textContent = item.name;

        // Create sublist for details
        const subUl = document.createElement("ul");
        const subLi = document.createElement("li");

        // Set subitem content (description, details, or technologies)
        if (category === "experience") subLi.textContent = item.description;
        else if (category === "education") subLi.textContent = item.details;
        else subLi.textContent = item.tech;

        subUl.appendChild(subLi);
        li.appendChild(subUl);
        ul.appendChild(li);
      });
    }

    // Append the generated list to the treeview and display it
    treeview.appendChild(ul);
    treeview.style.display = "block";

  } catch (err) {
    // Handle errors gracefully
    treeview.innerHTML = "<p>Error loading data. Please try again.</p>";
    treeview.style.display = "block";
    console.error("Error fetching data:", err);
  }
});

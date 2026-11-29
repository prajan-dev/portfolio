
const questionInput = document.querySelector("#question");
const suggestionButtons = document.querySelectorAll("#AskPortfolio .suggestion-button");
const portfolioForm = document.querySelector("#portfolio-form");
const portfolioAnswer = document.querySelector("#portfolio-answer");
const portfolioLoading = document.querySelector("#portfolio-loading");
const portfolioSources = document.querySelector("#portfolio-sources");
const portfolioSourceList = document.querySelector("#portfolio-source-list");

suggestionButtons.forEach(function(button) {
    button.addEventListener("click", function() {
        // Action goes here -- destination = source;

        questionInput.value = button.textContent.trim();
        portfolioAnswer.textContent = "";
        portfolioSourceList.textContent = "";
        portfolioSources.hidden = true;
        questionInput.focus();
    });
});




portfolioForm.addEventListener("submit",async function(event) {
    event.preventDefault(); //stop the page from reloading
    if (portfolioLoading.hidden === false) {
        return;
    }

    const question = questionInput.value.trim(); //Reads the typed question and removes spaces from both ends
    portfolioSourceList.textContent = "";
    portfolioSources.hidden = true;
    if (question === "") {   //Checks whether anything remains after trimming
        portfolioAnswer.textContent = "Please enter a question."; //	Displays a message in your answer paragraph
        return; //Stops this function when the question is empty
    }

    portfolioAnswer.textContent = "";
    portfolioLoading.hidden = false;
    try{
        const response = await fetch("https://portfolio-8n1g.onrender.com/ask", {
        method: "POST",
        headers: {
        "Content-Type": "application/json"
        },
        body: JSON.stringify({ question: question })
        });
        if (!response.ok){
            throw new Error("The API request failed.")

        }
        const data = await response.json();
        portfolioAnswer.textContent = data.answer;
        data.sources.forEach(function(source) {
            const sourceItem = document.createElement("li");
            if (source == "portfolio.md"){
                sourceItem.textContent = "Portfolio project details";
            } else {
                sourceItem.textContent = source;
            }
            portfolioSourceList.appendChild(sourceItem);
        });

        if (data.sources.length > 0) {
            portfolioSources.hidden = false;
        }
    }catch (error) {
        portfolioAnswer.textContent = "Unable to get an answer. Please try again.";
    } finally {
        portfolioLoading.hidden = true;
    }




});
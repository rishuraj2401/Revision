async function fetchData() {
    console.log("Start fetching");
    const data = await fakeApiCall(); // <-- pauses here
    console.log("Finished fetching:", data);
}

function otherTask() {
    console.log("Doing other task");
}

fetchData();
otherTask();

// Output:

// Start fetching
// Doing other task
// Finished fetching: { ...data... }
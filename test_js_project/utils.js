function usedFunction() {
    console.log("Used");
}

function unusedFunction() {
    console.log("Unused");
}

const unusedArrow = () => {
    console.log("Arrow Unused");
};

class UnusedClass {
    constructor() {}
}

const usedVar = 10;
const unusedVar = 20;

export { usedFunction, usedVar };

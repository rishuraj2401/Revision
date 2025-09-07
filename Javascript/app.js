var a
a=5
console.log("Welcome to JavaScript Practice Questions",a+2)
class classical {
     a=5
     b =16
    constructor( ab,  b) {
        this.a=ab
        this.b=b
    }
    give(){
        console.log("this is the output", this.a , " ====>", this.b)
        return this.a 
    }
    
}

var rishu = new classical(5555555, "commercial")

rishu.give()

var s1 =  new Set(["123", "123", 34,67])

s1.add(55)
console.log(s1, s1.values());

s1.delete("123")

s1.values()

console.log(s1, s1.values(), s1.has("123"));

var mp = new Map([[4,345232]])
mp.set(1,"5555")
key=mp.keys()
var a=mp.get(4)
console.log(mp.size, a, key);



// map and set me jyada tar kya hai , get , set, add, delete, sb dot se suru hota hai.


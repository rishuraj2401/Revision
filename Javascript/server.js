express = require('express')

app=express()

app.get('/',(req, res, next)=>{console.log("printing inside middle ware");
    next()
},
 (req, res)=>{
res.send('hiii')

})
app.listen('8000',()=>{console.log("sever is listening on port");
})

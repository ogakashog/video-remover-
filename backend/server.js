import express from "express"
import multer from "multer"
import { exec } from "child_process"
import path from "path"

const app = express()

const storage = multer.diskStorage({
destination:(req,file,cb)=>{
cb(null,"uploads/")
},
filename:(req,file,cb)=>{
const ext = path.extname(file.originalname)
cb(null, Date.now()+ext)
}
})

const upload = multer ({ storage })

app.use(express.static("frontend"))
app.use("/outputs", express.static("outputs"))

app.post("/upload", upload.single("video"), (req,res)=>{

console.log("Uploaded file:", req.file.path)

const inputVideo=req.file.path
const outputVideo="outputs/output.mp4"

const {x,y,w,h}=req.body

exec(`py backend/python/remove_text.py "${inputVideo}" "${outputVideo}" ${x} ${y} ${w} ${h}`, (err, stdout, stderr) => {

if (err) {
console.log("Python error:", err)
return res.json({ error: "processing failed" })
}

console.log(stdout)
console.log(stderr)

res.json({
file: "/outputs/output.mp4"
})
})
})
app.listen(3000,()=>{
console.log("Server running on port 3000")

})
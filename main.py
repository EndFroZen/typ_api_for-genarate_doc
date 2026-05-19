import os
import subprocess
import tempfile
from fastapi import FastAPI, Response
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel

app = FastAPI(title="Typst PDF Generator API")

@app.get("/", response_class=HTMLResponse)
async def serve_index():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()

class PreviewRequest(BaseModel):
    # กำหนดโครงสร้างข้อมูลที่ Backend หลักจะส่งมา
    patient_name: str = "นางบำรุง อินประสิทธิ์"
    hn: str = "0000506"
    # เพิ่มฟิลด์อื่นๆ ตามต้องการ

@app.post("/api/preview")
async def generate_preview(data: PreviewRequest):
    font_dir = os.path.join(os.getcwd(), "font")
    input_typ = os.path.join(os.getcwd(), "template", "sprdd", "lab", "test.typ")
    
    # สร้าง Temporary Directory สำหรับ Request นี้โดยเฉพาะ
    # เมื่อจบ Block 'with' โฟลเดอร์และไฟล์ข้างในจะถูกลบทิ้งอัตโนมัติ (ไม่รกเครื่อง)
    with tempfile.TemporaryDirectory() as temp_dir:
        output_pdf = os.path.join(temp_dir, "output.pdf")
        
        # สั่ง Typst ให้ compile ไฟล์ไปยัง temp directory
        try:
            subprocess.run([
                "typst", 
                "compile", 
                "--font-path", font_dir, 
                input_typ, 
                output_pdf
            ], check=True, capture_output=True)
            
            # อ่านไฟล์ PDF ที่สร้างเสร็จแล้วเก็บไว้ใน Memory (RAM)
            with open(output_pdf, "rb") as f:
                pdf_bytes = f.read()
                
            # ส่ง Byte กลับไปให้ Backend หลัก (ไม่ต้องทิ้งไฟล์ FileResponse ไว้)
            from fastapi import Response
            return Response(content=pdf_bytes, media_type="application/pdf")
            
        except subprocess.CalledProcessError as e:
            return {"error": "Failed to generate PDF", "details": e.stderr.decode('utf-8')}

@app.post('/')

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

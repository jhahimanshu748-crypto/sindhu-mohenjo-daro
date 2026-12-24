@echo off
title Sindhu: Rise of Mohenjo-daro - PC Edition
cd /d "%~dp0"

where python >nul 2>nul
if %errorlevel%==0 (
    python "%~dp0launch_pc.py"
    goto :done
)

where py >nul 2>nul
if %errorlevel%==0 (
    py -3 "%~dp0launch_pc.py"
    goto :done
)

echo Python 3 was not found in PATH. Trying Node.js fallback server...
where node >nul 2>nul
if %errorlevel%==0 (
    node -e "const http=require('http'),fs=require('fs'),path=require('path'),cp=require('child_process');const root=path.join(process.cwd(),'game');const mime={'.html':'text/html','.js':'application/javascript','.mjs':'application/javascript','.css':'text/css','.png':'image/png','.ogg':'audio/ogg','.wav':'audio/wav','.json':'application/json','.webmanifest':'application/manifest+json','.svg':'image/svg+xml'};const srv=http.createServer((q,r)=>{let u=decodeURIComponent((q.url||'/').split('?')[0]);if(u==='/')u='/index.html';let f=path.join(root,u);if(!fs.existsSync(f)){r.writeHead(404);return r.end('Not found');}r.writeHead(200,{'Content-Type':mime[path.extname(f).toLowerCase()]||'application/octet-stream'});fs.createReadStream(f).pipe(r);});srv.listen(0,'127.0.0.1',()=>{const p=srv.address().port,url='http://127.0.0.1:'+p+'/index.html';console.log('Playing at '+url);cp.exec('start \"\" \"'+url+'\"');});"
    goto :done
)

echo Neither Python 3 nor Node.js was found on this PC.
pause

:done

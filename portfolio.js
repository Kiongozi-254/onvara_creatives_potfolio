// Data storage
let data = {
  categories:["Branding","UI/UX","Web Development","Creative Coding"],
  subcategories:[{cat:"Branding", name:"Logo Design"},{cat:"Branding", name:"Packaging & Print"},{cat:"UI/UX",name:"UI/UX Design"}],
  projects:[]
};

// Admin password
const ADMIN_PASSWORD = "onvara2025";

// Admin login
document.getElementById("adminBtn").onclick = () => {
  let p = prompt("Enter Admin Password:");
  if(p===ADMIN_PASSWORD){ document.getElementById("admin").classList.remove("hidden"); }
  else alert("Wrong password!");
};

// Populate categories/subcategories in admin
const projCat = document.getElementById("projCat");
const projSub = document.getElementById("projSub");
data.categories.forEach(c=>projCat.innerHTML+=`<option>${c}</option>`);
data.subcategories.forEach(s=>projSub.innerHTML+=`<option>${s.name}</option>`);

// Drag & drop upload
const dropZone=document.getElementById("dropZone");
const fileInput=document.getElementById("fileInput");
const previewGrid=document.getElementById("previewGrid");
let uploadFiles=[];

dropZone.addEventListener("click",()=>fileInput.click());
dropZone.addEventListener("dragover",e=>{e.preventDefault();dropZone.classList.add("dragover");});
dropZone.addEventListener("dragleave",e=>{e.preventDefault();dropZone.classList.remove("dragover");});
dropZone.addEventListener("drop",e=>{e.preventDefault();dropZone.classList.remove("dragover");handleFiles(e.dataTransfer.files);});
fileInput.addEventListener("change",e=>handleFiles(e.target.files));

function handleFiles(files){for(let file of files)uploadFiles.push(file);renderPreviews();}
function renderPreviews(){previewGrid.innerHTML="";uploadFiles.forEach((file,i)=>{const url=URL.createObjectURL(file);const img=document.createElement("img");img.src=url;img.title="Click to remove";img.addEventListener("click",()=>{uploadFiles.splice(i,1);renderPreviews();});previewGrid.appendChild(img);});}

// Add project
document.getElementById("addProj").onclick=()=>{
  let cat=projCat.value, sub=projSub.value, title=document.getElementById("projTitle").value, desc=document.getElementById("projDesc").value, cover=document.getElementById("coverUrl").value;
  if(!title||(!cover&&uploadFiles.length===0)) return alert("Add title and images");
  let images=cover? [cover]:[];
  for(let f of uploadFiles) images.push(URL.createObjectURL(f));
  data.projects.push({cat,sub,title,desc,images});
  loadLogoProjects();
  uploadFiles=[];renderPreviews();
};

// Populate Logo Designs section
function loadLogoProjects(){
  const logoGrid=document.getElementById("logoGrid");
  const logos=data.projects.filter(p=>p.sub.toLowerCase()==="logo design");
  logoGrid.innerHTML=logos.map(p=>`<div class="project-card" onclick="openModal(${data.projects.indexOf(p)})"><img src="${p.images[0]}"><h4>${p.title}</h4></div>`).join("");
}
loadLogoProjects();

// Modal
function openModal(index){
  const p=data.projects[index];
  document.getElementById("modalTitle").innerText=p.title;
  document.getElementById("modalDesc").innerText=p.desc;
  document.getElementById("modalMeta").innerText=`${p.cat} • ${p.sub}`;
  let thumbsHtml="";
  p.images.forEach(img=>thumbsHtml+=`<img src="${img}" onclick="setMain('${img}')">`);
  document.getElementById("carouselThumbs").innerHTML=thumbsHtml;
  setMain(p.images[0]);
  document.getElementById("modal").style.display="flex";
}
function setMain(img){document.getElementById("carouselMain").src=img;}
document.getElementById("modalClose").onclick=()=>{document.getElementById("modal").style.display="none";}

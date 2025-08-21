<template>
  <div class="container">
    <img id="logo" src="/logo.png" alt="Logo MKF" />

    <input type="file" @change="chargerFichier" />
    <button @click="envoyerAuBackend">Ajouter l'effet slowed</button>

    <div v-if="audioUrl" class="pre-ecoute">
      <h2>Pré-écoute :</h2>
      <audio :src="audioUrl" controls></audio>

      <div class="download-btn">
        <a :href="downloadUrl" download="slowed.wav">
          <button>Télécharger le fichier slowed</button>
        </a>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue"
import axios from "axios"

const fichier = ref(null)
const audioUrl = ref(null) 
const downloadUrl = ref(null)

const chargerFichier = (event) => {
  fichier.value = event.target.files[0]
}

const envoyerAuBackend = async () => {
  if (!fichier.value) return
  const formData = new FormData()
  formData.append("file", fichier.value)

  const response = await axios.post("http://localhost:5000/slowed", formData, {
    responseType: "blob"
  })

  audioUrl.value = URL.createObjectURL(new Blob([response.data]))
  downloadUrl.value = audioUrl.value
}
</script>

<style scoped>
.container {
  display: flex;
  flex-direction: column;
  align-items: center;      
  justify-content: center;  
  min-height: 100vh;       
  gap: 15px;            
  text-align: center;
}

#logo {
  max-width: 150px;
  height: auto;
}

.download-btn {
  margin-top: 10px;
}

.pre-ecoute {
  margin-top: 10px;
}
</style>

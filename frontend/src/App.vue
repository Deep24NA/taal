
<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { getBackendStatus } from './services/api';

const backendStatus = ref('Checking...');
const error = ref('');

onMounted(async () => {
  try {
    const result = await getBackendStatus();
    backendStatus.value = result.backend;
    console.log(result.message)
  } catch {
    backendStatus.value = 'Disconnected';
    error.value = 'Could not connect to Taal backend';
  }
});
</script>

<template>
  <main class="app">
    <h1>TAAL</h1>
    <p>AI DJ Desktop Application</p>

    <div class="status">
      <span>Backend status:</span>
      <strong>{{ backendStatus }}</strong>
    </div>

    <p v-if="error">{{ error }}</p>
  </main>
</template>

<style scoped>
.app {
  font-family: Arial, sans-serif;
  padding: 50px;
  color: #fff;
  background: #171717;
  min-height: 100vh;
}

h1 {
  font-size: 48px;
  letter-spacing: 8px;
}

.status {
  margin-top: 30px;
  padding: 20px;
  background: #262626;
  border-radius: 12px;
  display: flex;
  gap: 15px;
}
</style>

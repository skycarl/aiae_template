<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { apiClient } from '../lib/api-client';
import { logger } from '../lib/logger';

interface Item {
  id: string;
  name: string;
  description: string | null;
  created_by: string;
  created_at: string;
}

const items = ref<Item[]>([]);
const loading = ref(true);
const error = ref<string | null>(null);

// Form state
const newItemName = ref('');
const newItemDescription = ref('');
const creating = ref(false);

async function fetchItems() {
  try {
    loading.value = true;
    error.value = null;
    items.value = await apiClient.getItems();
  } catch (err) {
    error.value = 'Failed to load items';
    logger.error('Failed to fetch items:', err);
  } finally {
    loading.value = false;
  }
}

async function createItem() {
  if (!newItemName.value.trim()) return;

  try {
    creating.value = true;
    const newItem = await apiClient.createItem({
      name: newItemName.value.trim(),
      description: newItemDescription.value.trim() || undefined,
    });
    items.value.push(newItem);
    newItemName.value = '';
    newItemDescription.value = '';
    logger.info('Created item:', newItem.id);
  } catch (err) {
    error.value = 'Failed to create item';
    logger.error('Failed to create item:', err);
  } finally {
    creating.value = false;
  }
}

async function deleteItem(itemId: string) {
  try {
    await apiClient.deleteItem(itemId);
    items.value = items.value.filter(item => item.id !== itemId);
    logger.info('Deleted item:', itemId);
  } catch (err) {
    error.value = 'Failed to delete item';
    logger.error('Failed to delete item:', err);
  }
}

onMounted(() => {
  fetchItems();
});
</script>

<template>
  <div class="item-list">
    <!-- Create form -->
    <form @submit.prevent="createItem" class="create-form">
      <div class="form-group">
        <input
          v-model="newItemName"
          type="text"
          placeholder="Item name"
          :disabled="creating"
        />
      </div>
      <div class="form-group">
        <input
          v-model="newItemDescription"
          type="text"
          placeholder="Description (optional)"
          :disabled="creating"
        />
      </div>
      <button type="submit" :disabled="creating || !newItemName.trim()">
        {{ creating ? 'Creating...' : 'Add Item' }}
      </button>
    </form>

    <!-- Error message -->
    <div v-if="error" class="error">
      {{ error }}
      <button @click="fetchItems" class="retry-btn">Retry</button>
    </div>

    <!-- Loading state -->
    <div v-if="loading" class="loading">
      Loading items...
    </div>

    <!-- Items list -->
    <ul v-else-if="items.length > 0" class="items">
      <li v-for="item in items" :key="item.id" class="item">
        <div class="item-info">
          <strong>{{ item.name }}</strong>
          <span v-if="item.description" class="description">{{ item.description }}</span>
          <span class="meta">Created {{ new Date(item.created_at).toLocaleDateString() }}</span>
        </div>
        <button @click="deleteItem(item.id)" class="delete-btn">Delete</button>
      </li>
    </ul>

    <!-- Empty state -->
    <div v-else class="empty">
      No items yet. Create one above!
    </div>
  </div>
</template>

<style scoped>
.item-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.create-form {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.form-group {
  flex: 1;
  min-width: 200px;
}

.error {
  background-color: #fef2f2;
  border: 1px solid #fecaca;
  color: var(--color-error);
  padding: 0.75rem;
  border-radius: 0.375rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.retry-btn {
  background-color: transparent;
  color: var(--color-error);
  border: 1px solid var(--color-error);
  padding: 0.25rem 0.5rem;
  font-size: 0.75rem;
}

.loading, .empty {
  text-align: center;
  padding: 2rem;
  color: var(--color-text-muted);
}

.items {
  list-style: none;
}

.item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem;
  background-color: white;
  border: 1px solid var(--color-border);
  border-radius: 0.375rem;
  margin-bottom: 0.5rem;
}

.item-info {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.description {
  color: var(--color-text-muted);
  font-size: 0.875rem;
}

.meta {
  color: var(--color-text-muted);
  font-size: 0.75rem;
}

.delete-btn {
  background-color: transparent;
  color: var(--color-error);
  border: 1px solid var(--color-error);
  padding: 0.25rem 0.5rem;
  font-size: 0.75rem;
}

.delete-btn:hover {
  background-color: var(--color-error);
  color: white;
}
</style>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { listInspections } from './api/inspections'

const inspections = ref([])
const loading = ref(true)
const error = ref('')

const totalSampleSize = computed(() =>
  inspections.value.reduce((sum, item) => sum + item.sample_size, 0)
)

const totalDefects = computed(() =>
  inspections.value.reduce((sum, item) => sum + item.defect_count, 0)
)

const passRate = computed(() => {
  if (!inspections.value.length) return '0%'
  const passCount = inspections.value.filter((item) => item.result === 'pass').length
  return `${Math.round((passCount / inspections.value.length) * 100)}%`
})

const resultText = {
  pass: '合格',
  fail: '不合格',
  rework: '返工'
}

async function loadInspections() {
  loading.value = true
  error.value = ''

  try {
    inspections.value = await listInspections()
  } catch (err) {
    error.value = '无法读取检验数据，请确认后端服务已启动。'
  } finally {
    loading.value = false
  }
}

onMounted(loadInspections)
</script>

<template>
  <main class="app-shell">
    <aside class="sidebar">
      <div>
        <p class="eyebrow">Phoenix QMS</p>
        <h1>鞋厂品质管理系统</h1>
      </div>

      <nav class="nav-list" aria-label="主导航">
        <a class="active" href="#">品质看板</a>
        <a href="#">检验记录</a>
        <a href="#">缺陷分析</a>
        <a href="#">供应商质量</a>
        <a href="#">系统设置</a>
      </nav>
    </aside>

    <section class="content">
      <header class="topbar">
        <div>
          <p class="eyebrow">今日概览</p>
          <h2>品质检验工作台</h2>
        </div>
        <button type="button" @click="loadInspections">刷新数据</button>
      </header>

      <section class="metrics" aria-label="品质指标">
        <article>
          <span>检验批次</span>
          <strong>{{ inspections.length }}</strong>
        </article>
        <article>
          <span>抽检数量</span>
          <strong>{{ totalSampleSize }}</strong>
        </article>
        <article>
          <span>缺陷数量</span>
          <strong>{{ totalDefects }}</strong>
        </article>
        <article>
          <span>批次合格率</span>
          <strong>{{ passRate }}</strong>
        </article>
      </section>

      <section class="table-panel">
        <div class="section-heading">
          <h3>最近检验记录</h3>
          <span v-if="loading">加载中...</span>
          <span v-else>{{ inspections.length }} 条记录</span>
        </div>

        <p v-if="error" class="error-message">{{ error }}</p>

        <div v-else class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>订单号</th>
                <th>款号</th>
                <th>产线</th>
                <th>检验员</th>
                <th>日期</th>
                <th>抽检</th>
                <th>缺陷</th>
                <th>结果</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="item in inspections" :key="item.id">
                <td>{{ item.order_no }}</td>
                <td>{{ item.style_no }}</td>
                <td>{{ item.production_line }}</td>
                <td>{{ item.inspector }}</td>
                <td>{{ item.inspected_at }}</td>
                <td>{{ item.sample_size }}</td>
                <td>{{ item.defect_count }}</td>
                <td>
                  <span class="status" :class="item.result">{{ resultText[item.result] }}</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </section>
  </main>
</template>

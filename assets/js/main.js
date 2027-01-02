const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]')
const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl))

const copyIconSvg = `
<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false">
  <path fill="currentColor" fill-rule="evenodd" d="M4 2a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2zm2-1a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1V2a1 1 0 0 0-1-1zM2 5a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h8a1 1 0 0 0 1-1v-1h1v1a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h1v1z"/>
</svg>`

const copyText = async (text) => {
  if (navigator.clipboard && window.isSecureContext) {
    await navigator.clipboard.writeText(text)
    return
  }

  const textarea = document.createElement('textarea')
  textarea.value = text
  textarea.setAttribute('readonly', '')
  textarea.style.position = 'fixed'
  textarea.style.left = '-9999px'
  document.body.appendChild(textarea)
  textarea.select()
  const copied = document.execCommand('copy')
  document.body.removeChild(textarea)
  if (!copied) {
    throw new Error('Copy command failed')
  }
}

const setupCodeCopyButtons = () => {
  const blocks = document.querySelectorAll('.highlight')
  blocks.forEach((block) => {
    if (block.querySelector('.code-copy-btn')) {
      return
    }

    const code = block.querySelector('pre > code')
    if (!code) {
      return
    }

    const button = document.createElement('button')
    button.type = 'button'
    button.className = 'code-copy-btn'
    button.innerHTML = copyIconSvg
    button.setAttribute('aria-label', 'Copy code block')
    button.title = 'Copy'

    button.addEventListener('click', async () => {
      const text = code.innerText.replace(/\n$/, '')
      try {
        await copyText(text)
        button.setAttribute('aria-label', 'Copied')
        button.title = 'Copied'
        button.classList.add('is-copied')
      } catch (err) {
        button.setAttribute('aria-label', 'Copy failed')
        button.title = 'Copy failed'
      }

      window.setTimeout(() => {
        button.setAttribute('aria-label', 'Copy code block')
        button.title = 'Copy'
        button.classList.remove('is-copied')
      }, 1400)
    })

    block.appendChild(button)
  })
}

const setupMultiScroller = (carousel) => {
  const maxPerSlide = parseInt(carousel.getAttribute('data-max-per-slide') || carousel.getAttribute('data-per-slide'), 10) || 1
  const itemMinWidth = Math.max(1, parseInt(carousel.getAttribute('data-item-min-width'), 10) || 220)
  const isResponsive = carousel.getAttribute('data-responsive') === 'true'
  const intervalMs = parseInt(carousel.getAttribute('data-interval'), 10) || 5000

  const viewport = carousel.querySelector('.carousel-multi-viewport')
  const track = carousel.querySelector('.carousel-multi-track')
  if (!viewport || !track) {
    return
  }

  const originalItems = Array.from(track.children)
  if (!originalItems.length) {
    return
  }

  let index = 0
  let isAnimating = false
  let currentPerSlide = 0

  const getPerSlide = () => {
    if (!isResponsive) {
      return maxPerSlide
    }

    const availableWidth = viewport.clientWidth || carousel.clientWidth || 0
    if (availableWidth <= 0) {
      return 1
    }

    const gapValue = window.getComputedStyle(carousel).getPropertyValue('--carousel-gap')
    const gap = Math.max(0, parseFloat(gapValue) || 0)
    const fitByWidth = Math.floor((availableWidth + gap) / (itemMinWidth + gap))
    return Math.max(1, Math.min(maxPerSlide, fitByWidth || 1))
  }

  const rebuildTrack = (perSlide) => {
    const safePerSlide = Math.max(1, Math.min(perSlide, originalItems.length))
    carousel.style.setProperty('--carousel-per-slide', String(safePerSlide))
    track.innerHTML = ''
    originalItems.forEach((item) => {
      track.appendChild(item)
    })

    if (originalItems.length > 1) {
      const clonesBefore = originalItems.slice(-safePerSlide).map(item => item.cloneNode(true))
      const clonesAfter = originalItems.slice(0, safePerSlide).map(item => item.cloneNode(true))
      clonesBefore.forEach(node => track.insertBefore(node, track.firstChild))
      clonesAfter.forEach(node => track.appendChild(node))
      index = safePerSlide
    } else {
      index = 0
    }
    currentPerSlide = safePerSlide
  }

  rebuildTrack(getPerSlide())

  const setPosition = (animate = true) => {
    const current = track.children[index]
    if (!current) {
      return
    }
    const offset = Math.max(0, current.offsetLeft - track.children[0].offsetLeft)
    track.style.transition = animate ? 'transform 0.5s ease' : 'none'
    track.style.transform = `translateX(-${offset}px)`
  }

  const move = (direction) => {
    if (isAnimating) {
      return
    }
    isAnimating = true
    index += direction
    setPosition(true)
  }

  const onTransitionEnd = () => {
    const totalOriginal = originalItems.length
    const firstOriginal = currentPerSlide
    const lastOriginal = currentPerSlide + totalOriginal - 1

    if (index > lastOriginal) {
      index = firstOriginal
      setPosition(false)
    } else if (index < firstOriginal) {
      index = lastOriginal
      setPosition(false)
    }
    isAnimating = false
  }

  const applyLayout = () => {
    const nextPerSlide = getPerSlide()
    if (nextPerSlide !== currentPerSlide) {
      rebuildTrack(nextPerSlide)
    }
    setPosition(false)
  }

  setPosition(false)
  track.addEventListener('transitionend', onTransitionEnd)

  const prevBtn = carousel.querySelector('[data-carousel-action="prev"]')
  const nextBtn = carousel.querySelector('[data-carousel-action="next"]')
  if (prevBtn) {
    prevBtn.addEventListener('click', () => move(-1))
  }
  if (nextBtn) {
    nextBtn.addEventListener('click', () => move(1))
  }

  let timer = null
  const startAuto = () => {
    if (intervalMs > 0) {
      timer = window.setInterval(() => move(1), intervalMs)
    }
  }

  const stopAuto = () => {
    if (timer) {
      window.clearInterval(timer)
      timer = null
    }
  }

  carousel.addEventListener('mouseenter', stopAuto)
  carousel.addEventListener('mouseleave', startAuto)
  startAuto()

  window.addEventListener('resize', applyLayout)
  window.addEventListener('load', applyLayout, { once: true })

  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(applyLayout).catch(() => {})
  }

  if ('ResizeObserver' in window) {
    const resizeObserver = new ResizeObserver(() => {
      applyLayout()
    })
    resizeObserver.observe(carousel)
    resizeObserver.observe(viewport)
  }

  const images = carousel.querySelectorAll('img')
  if (images.length) {
    let pending = images.length
    images.forEach((img) => {
      if (img.complete) {
        pending -= 1
      } else {
        img.addEventListener('load', () => {
          pending -= 1
          if (pending === 0) {
            setPosition(false)
          }
        }, { once: true })
      }
    })
    if (pending === 0) {
      setPosition(false)
    }
  }

  requestAnimationFrame(() => {
    requestAnimationFrame(() => {
      applyLayout()
    })
  })
}

const setupMultiCarousels = () => {
  const carousels = document.querySelectorAll('.carousel-multi[data-max-per-slide], .carousel-multi[data-per-slide]')
  carousels.forEach(setupMultiScroller)
}

const setupHardwareSignerFilters = () => {
  const filterRoots = document.querySelectorAll('[data-hardware-signer-filter]')

  filterRoots.forEach((root) => {
    if (root.dataset.filterBound === 'true') {
      return
    }

    const buttons = Array.from(root.querySelectorAll('[data-connection-type]'))
    const cards = Array.from(root.querySelectorAll('[data-hardware-signer-card]'))
    const emptyState = root.querySelector('[data-hardware-signer-empty]')
    const grid = root.querySelector('[data-hardware-signer-grid]')
    const sortSelect = root.querySelector('[data-hardware-signer-sort]')
    const hasFilterButtons = buttons.length > 0

    if (!cards.length || !grid) {
      return
    }

    root.dataset.filterBound = 'true'

    const setButtonState = (button, isActive) => {
      button.setAttribute('aria-pressed', isActive ? 'true' : 'false')
      button.classList.toggle('is-active', isActive)
    }

    const getActiveTypes = () => new Set(
      buttons
        .filter(button => button.getAttribute('aria-pressed') === 'true')
        .map(button => button.dataset.connectionType)
        .filter(Boolean)
    )

    const collator = new Intl.Collator(undefined, {
      numeric: true,
      sensitivity: 'base'
    })

    const sortCards = () => {
      if (!sortSelect) {
        return
      }

      const sortValue = sortSelect.value || 'alpha-asc'
      const sortedCards = [...cards]

      if (sortValue === 'manual') {
        sortedCards
          .sort((left, right) => (
            Number(left.dataset.originalIndex || 0) - Number(right.dataset.originalIndex || 0)
          ))
          .forEach((card) => grid.appendChild(card))
        return
      }

      sortedCards.sort((left, right) => {
        const leftName = left.dataset.sortName || ''
        const rightName = right.dataset.sortName || ''
        if (sortValue === 'price-asc' || sortValue === 'price-desc') {
          const leftPrice = left.dataset.sortPrice === '' ? null : Number(left.dataset.sortPrice)
          const rightPrice = right.dataset.sortPrice === '' ? null : Number(right.dataset.sortPrice)
          if (leftPrice === null || rightPrice === null) {
            if (leftPrice !== rightPrice) return leftPrice === null ? 1 : -1
          } else if (leftPrice !== rightPrice) {
            return sortValue === 'price-desc' ? rightPrice - leftPrice : leftPrice - rightPrice
          }
        }
        const result = collator.compare(leftName, rightName)

        if (result !== 0) {
          return sortValue === 'alpha-desc' ? -result : result
        }

        return Number(left.dataset.originalIndex || 0) - Number(right.dataset.originalIndex || 0)
      })

      sortedCards.forEach((card) => grid.appendChild(card))
    }

    const updateCards = () => {
      const activeTypes = getActiveTypes()
      let visibleCount = 0

      cards.forEach((card) => {
        const supportedTypes = (card.dataset.connectionTypes || '')
          .split(',')
          .map(type => type.trim())
          .filter(Boolean)

        const isVisible = !hasFilterButtons || activeTypes.size === 0 || (
          supportedTypes.some(type => activeTypes.has(type))
        )
        card.hidden = !isVisible

        if (isVisible) {
          visibleCount += 1
        }
      })

      if (emptyState) {
        emptyState.hidden = visibleCount > 0
      }
    }

    buttons.forEach((button) => {
      setButtonState(button, false)
      button.addEventListener('click', () => {
        const isActive = button.getAttribute('aria-pressed') === 'true'
        setButtonState(button, !isActive)
        updateCards()
        if (grid.scrollLeft) {
          grid.scrollLeft = 0
        }
      })
    })

    if (sortSelect) {
      sortSelect.addEventListener('change', () => {
        sortCards()
        updateCards()
      })
    }

    sortCards()
    updateCards()
  })
}

const setupYoutubeFacades = () => {
  const facades = document.querySelectorAll('.js-youtube-facade')
  facades.forEach((facade) => {
    if (facade.dataset.facadeBound === 'true') {
      return
    }
    const button = facade.querySelector('.js-youtube-play')
    const videoId = facade.dataset.youtubeId
    if (!button || !videoId) {
      return
    }
    facade.dataset.facadeBound = 'true'

    button.addEventListener('click', () => {
      const iframe = document.createElement('iframe')
      iframe.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(videoId)}?autoplay=1&rel=0&cc_load_policy=1`
      iframe.title = facade.dataset.videoTitle || 'Bitcoin-Safe video'
      iframe.loading = 'lazy'
      iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share'
      iframe.referrerPolicy = 'strict-origin-when-cross-origin'
      iframe.allowFullscreen = true
      facade.innerHTML = ''
      facade.classList.add('is-loaded')
      facade.appendChild(iframe)
    })
  })
}

const setupHeroShowcase = () => {
  const showcases = document.querySelectorAll('.js-hero-showcase')
  showcases.forEach((showcase) => {
    if (showcase.dataset.tabsBound === 'true') {
      return
    }
    const tabs = Array.from(showcase.querySelectorAll('[data-hero-target]'))
    const panels = Array.from(showcase.querySelectorAll('.bs-app-window__panel'))
    if (!tabs.length || !panels.length) {
      return
    }
    showcase.dataset.tabsBound = 'true'

    const activate = (targetId) => {
      tabs.forEach((tab) => {
        const active = tab.dataset.heroTarget === targetId
        tab.classList.toggle('is-active', active)
        tab.setAttribute('aria-selected', active ? 'true' : 'false')
        tab.tabIndex = active ? 0 : -1
      })
      panels.forEach((panel) => {
        panel.hidden = panel.id !== `hero-panel-${targetId}`
      })
    }

    tabs.forEach((tab, idx) => {
      tab.addEventListener('click', () => activate(tab.dataset.heroTarget))
      tab.addEventListener('keydown', (event) => {
        if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') {
          return
        }
        event.preventDefault()
        const nextIndex = event.key === 'ArrowRight'
          ? (idx + 1) % tabs.length
          : (idx - 1 + tabs.length) % tabs.length
        const nextTab = tabs[nextIndex]
        activate(nextTab.dataset.heroTarget)
        nextTab.focus()
      })
    })
  })
}

const setupFeatureTabs = () => {
  const groups = document.querySelectorAll('.js-feature-tabs')
  groups.forEach((group) => {
    if (group.dataset.tabsBound === 'true') {
      return
    }
    const tabs = Array.from(group.querySelectorAll('[data-feature-target]'))
    const panels = Array.from(group.querySelectorAll('[role="tabpanel"]'))
    if (!tabs.length || !panels.length) {
      return
    }
    group.dataset.tabsBound = 'true'

    const activate = (targetId) => {
      tabs.forEach((tab) => {
        const active = tab.dataset.featureTarget === targetId
        tab.classList.toggle('is-active', active)
        tab.setAttribute('aria-selected', active ? 'true' : 'false')
        tab.tabIndex = active ? 0 : -1
      })
      panels.forEach((panel) => {
        panel.hidden = panel.id !== `feature-panel-${targetId}`
      })
    }

    tabs.forEach((tab, idx) => {
      tab.addEventListener('click', () => activate(tab.dataset.featureTarget))
      tab.addEventListener('keydown', (event) => {
        if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') {
          return
        }
        event.preventDefault()
        const nextIndex = event.key === 'ArrowRight'
          ? (idx + 1) % tabs.length
          : (idx - 1 + tabs.length) % tabs.length
        const nextTab = tabs[nextIndex]
        activate(nextTab.dataset.featureTarget)
        nextTab.focus()
      })
    })
  })
}

const setupProductDemo = () => {
  const link = document.querySelector('.bs-demo')
  const dialog = document.querySelector('.bs-demo-player')
  if (!link || !dialog?.showModal) return

  const video = dialog.querySelector('video')
  link.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
    event.preventDefault()
    dialog.showModal()
    video.play().catch(() => { /* Native controls remain available. */ })
  })
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close()
  })
  dialog.addEventListener('close', () => video.pause())
}

const initSite = () => {
  setupProductDemo()
  setupMultiCarousels()
  setupCodeCopyButtons()
  setupHardwareSignerFilters()
  setupYoutubeFacades()
  setupHeroShowcase()
  setupFeatureTabs()
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initSite)
} else {
  initSite()
}

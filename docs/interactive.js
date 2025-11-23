document.addEventListener('DOMContentLoaded', () => {
	const navLinks = document.querySelectorAll('.nav-link');
	const sections = document.querySelectorAll('.section');

	function activateSection(targetId) {
		sections.forEach(section => {
			const isActive = section.id === targetId;
			section.classList.toggle('active', isActive);
			if (isActive) {
				const iframe = section.querySelector('iframe[data-src]');
				if (iframe && !iframe.src) {
					iframe.src = iframe.dataset.src;
				}
			}
		});

		navLinks.forEach(link => {
			link.classList.toggle('active', link.dataset.section === targetId);
		});
	}

	navLinks.forEach(link => {
		link.addEventListener('click', () => {
			const target = link.dataset.section;
			if (target) {
				activateSection(target);
			}
		});
	});

	const initial = document.querySelector('.nav-link.active');
	if (initial) {
		activateSection(initial.dataset.section);
	}
});

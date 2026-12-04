/* Small front-end helpers of the theme (no framework). */
( function () {
	var reduceMotion = window.matchMedia( '(prefers-reduced-motion: reduce)' ).matches;

	/* Main menu: menu button (phone and tablet, up to 1000 px) and submenu buttons. */
	var header = document.querySelector( '.bw-header' );
	var toggle = header && header.querySelector( '.bw-nav__toggle' );
	var desktop = window.matchMedia( '(min-width: 1001px)' );
	var setMenu = function ( open, returnFocus ) {
		if ( ! toggle ) {
			return;
		}
		header.classList.toggle( 'is-open', open );
		document.documentElement.classList.toggle( 'bw-nav-open', open );
		toggle.setAttribute( 'aria-expanded', open ? 'true' : 'false' );
		var label = toggle.getAttribute( open ? 'data-label-close' : 'data-label-open' );
		toggle.setAttribute( 'aria-label', label );
		var text = toggle.querySelector( '.screen-reader-text' );
		if ( text ) {
			text.textContent = label;
		}
		if ( ! open && returnFocus ) {
			toggle.focus();
		}
	};
	var closeSubmenus = function ( except ) {
		document.querySelectorAll( '.bw-nav .menu-item-has-children.is-open' ).forEach( function ( item ) {
			if ( item !== except ) {
				item.classList.remove( 'is-open' );
				item.querySelector( '.bw-nav__sub-toggle' ).setAttribute( 'aria-expanded', 'false' );
			}
		} );
	};
	if ( toggle ) {
		toggle.addEventListener( 'click', function () {
			setMenu( ! header.classList.contains( 'is-open' ), false );
		} );
		header.querySelectorAll( '.bw-nav a' ).forEach( function ( a ) {
			a.addEventListener( 'click', function () {
				setMenu( false, false );
				closeSubmenus( null );
			} );
		} );
		desktop.addEventListener( 'change', function () {
			setMenu( false, false );
		} );
	}
	document.querySelectorAll( '.bw-nav__sub-toggle' ).forEach( function ( button ) {
		button.addEventListener( 'click', function () {
			var item = button.parentElement;
			var open = ! item.classList.contains( 'is-open' );
			closeSubmenus( item );
			item.classList.toggle( 'is-open', open );
			button.setAttribute( 'aria-expanded', open ? 'true' : 'false' );
		} );
	} );
	document.addEventListener( 'keydown', function ( event ) {
		if ( 'Escape' !== event.key ) {
			return;
		}
		var openItem = document.querySelector( '.bw-nav .menu-item-has-children.is-open' );
		if ( openItem ) {
			closeSubmenus( null );
			openItem.querySelector( '.bw-nav__sub-toggle' ).focus();
		} else if ( header && header.classList.contains( 'is-open' ) ) {
			setMenu( false, true );
		}
	} );
	document.addEventListener( 'click', function ( event ) {
		if ( ! event.target.closest( '.bw-nav .menu-item-has-children' ) ) {
			closeSubmenus( null );
		}
	} );

	/* Floating "Zur Interessentenliste" button: hidden while the hero (which has its own main button)
	   or the footer (whose links it would cover) is visible. */
	var fab = document.querySelector( '.bw-fab' );
	var covers = Array.prototype.slice.call( document.querySelectorAll( '.bw-hero, .bw-page-hero--offer, .bw-footer' ) );
	if ( fab && covers.length && 'IntersectionObserver' in window ) {
		var visible = new Set();
		var observer = new IntersectionObserver( function ( entries ) {
			entries.forEach( function ( entry ) {
				if ( entry.isIntersecting ) {
					visible.add( entry.target );
				} else {
					visible.delete( entry.target );
				}
			} );
			fab.classList.toggle( 'is-hidden', visible.size > 0 );
		} );
		covers.forEach( function ( el ) {
			observer.observe( el );
		} );
	}

	/* Table of contents (legal pages): marks the section currently in view. */
	var tocLinks = document.querySelectorAll( '.bw-toc a[href^="#"]' );
	if ( tocLinks.length && 'IntersectionObserver' in window ) {
		var byId = {};
		var targets = [];
		tocLinks.forEach( function ( a ) {
			var target = document.getElementById( a.getAttribute( 'href' ).slice( 1 ) );
			if ( target ) {
				byId[ target.id ] = a;
				targets.push( target );
			}
		} );
		var mark = function () {
			var line = window.innerHeight * 0.3;
			var current = targets[ 0 ];
			targets.forEach( function ( el ) {
				if ( el.getBoundingClientRect().top <= line ) {
					current = el;
				}
			} );
			if ( window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2 ) {
				current = targets[ targets.length - 1 ]; /* page end: the last section cannot reach the line */
			}
			tocLinks.forEach( function ( a ) {
				var on = current && a === byId[ current.id ];
				a.classList.toggle( 'is-active', on );
				if ( on ) {
					a.setAttribute( 'aria-current', 'location' );
				} else {
					a.removeAttribute( 'aria-current' );
				}
			} );
		};
		var queued = false;
		window.addEventListener( 'scroll', function () {
			if ( ! queued ) {
				queued = true;
				window.requestAnimationFrame( function () {
					queued = false;
					mark();
				} );
			}
		}, { passive: true } );
		mark();
	}

	/* Profile highlights on mobile: one item at a time, advances every 4 s; pauses for a while after the visitor swipes. */
	var list = document.querySelector( '.bw-highlights__list' );
	var mobile = window.matchMedia( '(max-width: 820px)' );
	if ( ! list || reduceMotion ) {
		return;
	}
	var pausedUntil = 0;
	[ 'touchstart', 'pointerdown', 'wheel', 'focusin' ].forEach( function ( type ) {
		list.addEventListener( type, function () {
			pausedUntil = Date.now() + 10000;
		}, { passive: true } );
	} );
	window.setInterval( function () {
		if ( ! mobile.matches || Date.now() < pausedUntil || document.hidden ) {
			return;
		}
		var width = list.clientWidth;
		var next = Math.round( list.scrollLeft / width ) + 1;
		list.scrollTo( { left: next * width >= list.scrollWidth - 1 ? 0 : next * width } );
	}, 4000 );
}() );

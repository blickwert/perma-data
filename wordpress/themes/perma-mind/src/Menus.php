<?php
/**
 * Classic navigation menus (Appearance › Menus): main menu in the header, legal links and social media in the footer.
 *
 * Main menu: items with the CSS class `bw-nav__cta` are shown as the button in the header (and at the end of the
 * mobile menu). Items with children get a button that opens the submenu (keyboard and touch).
 * Social menu: the icon is chosen by the address (Instagram, Facebook, LinkedIn, …); the label stays for screen readers.
 *
 * @package PermaMind
 */

declare(strict_types=1);

namespace BW\PermaMind;

final class Menus {

	public const PRIMARY = 'primary';
	public const FOOTER  = 'footer';
	public const SOCIAL  = 'social';
	public const CTA     = 'bw-nav__cta';

	/** Address fragment => service name of the core social icons. */
	private const SERVICES = [
		'instagram.com' => 'instagram',
		'facebook.com'  => 'facebook',
		'linkedin.com'  => 'linkedin',
		'youtube.com'   => 'youtube',
		'youtu.be'      => 'youtube',
		'tiktok.com'    => 'tiktok',
		'x.com'         => 'x',
		'twitter.com'   => 'x',
		'xing.com'      => 'xing',
		'threads.net'   => 'threads',
		'mailto:'       => 'mail',
	];

	public function boot(): void {
		add_action( 'after_setup_theme', [ $this, 'register' ] );
		add_filter( 'walker_nav_menu_start_el', [ $this, 'item_output' ], 10, 4 );
		add_filter( 'nav_menu_link_attributes', [ $this, 'link_attributes' ], 10, 4 );
	}

	public function register(): void {
		register_nav_menus(
			[
				self::PRIMARY => __( 'Hauptmenü (Kopfbereich)', 'perma-mind' ),
				self::FOOTER  => __( 'Fußmenü (Rechtliches)', 'perma-mind' ),
				self::SOCIAL  => __( 'Social Media (Fußbereich)', 'perma-mind' ),
			]
		);
	}

	/**
	 * Submenu button after a parent link (main menu); icon instead of text (social menu).
	 *
	 * @param \WP_Post|object $item
	 * @param object          $args
	 */
	public function item_output( string $output, $item, int $depth, $args ): string {
		$location = (string) ( $args->theme_location ?? '' );
		$classes  = (array) ( $item->classes ?? [] );
		if ( self::PRIMARY === $location && in_array( 'menu-item-has-children', $classes, true ) ) {
			$output .= sprintf(
				'<button type="button" class="bw-nav__sub-toggle" aria-expanded="false" aria-label="%s">%s</button>',
				/* translators: %s: menu item label */
				esc_attr( sprintf( __( 'Untermenü %s', 'perma-mind' ), wp_strip_all_tags( (string) $item->title ) ) ),
				Icons::svg( 'chevron', 14 )
			);
		}
		if ( self::SOCIAL === $location ) {
			$label  = wp_strip_all_tags( (string) $item->title );
			$output = (string) preg_replace(
				'~(<a[^>]*>).*?(</a>)~s',
				'$1' . self::social_icon( (string) $item->url ) . '<span class="screen-reader-text">' . esc_html( $label ) . '</span>$2',
				$output,
				1
			);
		}
		return $output;
	}

	/**
	 * @param array<string, string> $atts
	 * @param \WP_Post|object       $item
	 * @param object                $args
	 * @return array<string, string>
	 */
	public function link_attributes( array $atts, $item, $args, int $depth = 0 ): array {
		if ( self::SOCIAL === ( $args->theme_location ?? '' ) && ! str_starts_with( (string) ( $item->url ?? '' ), 'mailto:' ) ) {
			$atts['target'] = '_blank';
			$atts['rel']    = 'noopener';
		}
		return $atts;
	}

	public static function service( string $url ): string {
		foreach ( self::SERVICES as $needle => $service ) {
			if ( str_contains( strtolower( $url ), $needle ) ) {
				return $service;
			}
		}
		return 'link';
	}

	/** SVG of the matching core social icon (WordPress ships them with the social links block). */
	public static function social_icon( string $url ): string {
		$service = self::service( $url );
		if ( function_exists( 'block_core_social_link_get_icon' ) ) {
			$svg = (string) block_core_social_link_get_icon( $service );
			if ( '' !== $svg ) {
				return str_replace( '<svg ', '<svg aria-hidden="true" focusable="false" ', $svg );
			}
		}
		return Icons::svg( 'globe', 24 );
	}

	/**
	 * Header buttons: the main menu items marked with the class bw-nav__cta.
	 *
	 * @return list<array{title: string, url: string}>
	 */
	public static function cta_items(): array {
		$locations = get_nav_menu_locations();
		if ( empty( $locations[ self::PRIMARY ] ) ) {
			return [];
		}
		$items = wp_get_nav_menu_items( $locations[ self::PRIMARY ] ) ?: [];
		$out   = [];
		foreach ( $items as $item ) {
			if ( in_array( self::CTA, (array) $item->classes, true ) ) {
				$out[] = [ 'title' => (string) $item->title, 'url' => (string) $item->url ];
			}
		}
		return $out;
	}
}

import * as _THREE from '/NicerAppWebOS/3rd-party/3D/libs/three.js/build/three.module.js';
import { isOrthographicCamera } from '../types';

export function notSupportedInOrthographicCamera(
	camera: _THREE.OrthographicCamera | _THREE.PerspectiveCamera,
	message: string
): camera is _THREE.OrthographicCamera {

	if ( isOrthographicCamera( camera ) ) {

		console.warn( `${ message } is not supported in OrthographicCamera` );
		return true;

	}

	return false;

}

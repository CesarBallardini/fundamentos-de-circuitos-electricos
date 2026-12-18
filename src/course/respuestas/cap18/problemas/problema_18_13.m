function problema_18_13()
  % Problema 18.13 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): senoides, portadora modulada y rampa.
  % a) cos(at − π/3) para todo t; b) sen πt desde t = −1; c) (1 + A sen at) cos bt; d) 1 − t entre 0 y 4.
  % Planteo: a) y c) senoides eternas: cada e^(jω0t) da 2πδ(ω − ω0); b) sen πt u(t + 1) = −sen π(t + 1) u(t + 1),
  % par de sen ω0t u(t) y corrimiento de −1 s; d) por partes entre 0 y 4.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F(ω) = %s\n', '$\pi\left[e^{-j\pi/3}\delta(\omega - a) + e^{j\pi/3}\delta(\omega + a)\right]$');
  printf('b) G(ω) = %s\n', ['$\dfrac{\pi}{2j}\left[\delta(\omega - \pi) - \delta(\omega + \pi)\right] - ', ...
         '\dfrac{\pi e^{j\omega}}{\pi^{2} - \omega^{2}}$']);
  printf('c) H(ω) = %s\n', ['$\pi\left[\delta(\omega - b) + \delta(\omega + b)\right] + ', ...
         '\dfrac{A\pi}{2j}\left[\delta(\omega - a - b) - \delta(\omega + a + b) + ', ...
         '\delta(\omega - a + b) - \delta(\omega + a - b)\right]$']);
  printf('d) I(ω) = %s\n', '$\dfrac{1 - j\omega - (1 + j3\omega)e^{-j4\omega}}{\omega^{2}}$');
end

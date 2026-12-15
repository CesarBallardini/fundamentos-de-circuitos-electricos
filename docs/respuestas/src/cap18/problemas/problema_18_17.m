function problema_18_17()
  % Problema 18.17 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): senoides que empiezan en t = 0.
  % a) cos 2t u(t); b) sen 10t u(t).
  % Planteo: Modulación del escalón: cos ω0t u(t) ⇔ ½[U(ω − ω0) + U(ω + ω0)] con U = πδ(ω) + 1/jω; igual para el
  % seno con 1/2j.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F(ω) = %s\n', ['$\dfrac{\pi}{2}\left[\delta(\omega - 2) + \delta(\omega + 2)\right] + ', ...
         '\dfrac{j\omega}{4 - \omega^{2}}$']);
  printf('b) F(ω) = %s\n', ['$\dfrac{\pi}{2j}\left[\delta(\omega - 10) - \delta(\omega + 10)\right] + ', ...
         '\dfrac{10}{100 - \omega^{2}}$']);
end

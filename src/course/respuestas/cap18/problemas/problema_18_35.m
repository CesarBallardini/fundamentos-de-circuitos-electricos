function problema_18_35()
  % Problema 18.35 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): propiedades con 1/(2 + jω).
  % Propiedades con F(ω) = 1/(2 + jω), es decir f = e^(−2t)u(t).
  % Planteo: a) f(3(t − 1/3)): (1/3)e^(−jω/3)F(ω/3); b) modulación; c) jωF; d) convolución: F²; e) j dF/dω.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) X(ω) = %s\n', '$\dfrac{e^{-j\omega/3}}{6 + j\omega}$');
  printf('b) Y(ω) = %s\n', ['$\dfrac{1}{2}\left[\dfrac{1}{2 + j(\omega - 5)} + \dfrac{1}{2 + j(\omega + ', ...
         '5)}\right]$']);
  printf('c) Z(ω) = %s\n', '$\dfrac{j\omega}{2 + j\omega}$');
  printf('d) H(ω) = %s\n', '$\dfrac{1}{(2 + j\omega)^{2}}$');
  printf('e) I(ω) = %s\n', '$\dfrac{1}{(2 + j\omega)^{2}}$');
end

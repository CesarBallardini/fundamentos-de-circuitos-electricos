function problema_18_23()
  % Problema 18.23 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): propiedades con 10/((2 + jω)(5 + jω)).
  % Propiedades con F(ω) = 10/((2 + jω)(5 + jω)).
  % Planteo: a) escalamiento con a = −3: (1/3)F(−ω/3); b) f(2(t − ½)): ½e^(−jω/2)F(ω/2); c) modulación; d) jωF; e)
  % F/jω + πF(0)δ(ω), con F(0) = 1.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) f(−3t) = %s\n', '$\dfrac{30}{(6 - j\omega)(15 - j\omega)}$');
  printf('b) f(2t − 1) = %s\n', '$\dfrac{20e^{-j\omega/2}}{(4 + j\omega)(10 + j\omega)}$');
  printf('c) f(t) cos 2t = %s\n', ['$\dfrac{5}{(2 + j(\omega - 2))(5 + j(\omega - 2))} + \dfrac{5}{(2 + j(\omega + 2))(5 ', ...
         '+ j(\omega + 2))}$']);
  printf('d) df/dt = %s\n', '$\dfrac{j10\omega}{(2 + j\omega)(5 + j\omega)}$');
  printf('e) integral de f = %s\n', '$\dfrac{10}{j\omega(2 + j\omega)(5 + j\omega)} + \pi\delta(\omega)$');
end

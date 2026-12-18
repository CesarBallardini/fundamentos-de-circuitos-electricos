function problema_18_24()
  % Problema 18.24 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): propiedades con la transformada de un pulso.
  % Propiedades con F(ω) = (j/ω)(e^(−jω) − 1), la transformada del pulso unitario entre 0 y 1.
  % Planteo: a) 3 ⇔ 6πδ(ω); b) corrimiento de 2 s; c) jωF; d) f(at) ⇔ F(ω/a)/|a| con a = 2/3 y 5/3.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) X(ω) = %s\n', '$\dfrac{j}{\omega}(e^{-j\omega} - 1) + 6\pi\delta(\omega)$');
  printf('b) Y(ω) = %s\n', '$\dfrac{j}{\omega}(e^{-j3\omega} - e^{-j2\omega})$');
  printf('c) H(ω) = %s\n', '$1 - e^{-j\omega}$');
  printf('d) G(ω) = %s\n', ['$6F(1.5\omega) + 6F(0.6\omega) = \dfrac{4j}{\omega}(e^{-j1.5\omega} - 1) + ', ...
         '\dfrac{10j}{\omega}(e^{-j0.6\omega} - 1)$']);
end

function problema_18_6()
  % Problema 18.6 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): escalones y rampa.
  % a) 5 entre 0 y 1 y 10 entre 1 y 2; b) 10 entre 0 y 1, salto a 5 y rampa hasta 0 en t = 2.
  % Planteo: Cada escalón de altura A entre a y b da A(e^(−jωa) − e^(−jωb))/jω; la rampa, por partes.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F(ω) = %s\n', '$\dfrac{5 + 5e^{-j\omega} - 10e^{-j2\omega}}{j\omega}$');
  printf('b) G(ω) = %s\n', ['$\dfrac{5\left[(1 + j\omega)e^{-j\omega} - e^{-j2\omega} - ', ...
         'j2\omega\right]}{\omega^{2}}$']);
end

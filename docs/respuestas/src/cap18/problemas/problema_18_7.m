function problema_18_7()
  % Problema 18.7 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): escalones y rampa de 0 a 10.
  % a) 2 entre 0 y 1 y 1 entre 1 y 2; b) rampa de 0 a 10 entre 0 y 2.
  % Planteo: Suma de pulsos rectangulares; la rampa 5t, por partes entre 0 y 2.
  % Las respuestas son expresiones; el programa las escribe como texto.
  printf('a) F1(ω) = %s\n', '$\dfrac{2 - e^{-j\omega} - e^{-j2\omega}}{j\omega}$');
  printf('b) F2(ω) = %s\n', '$\dfrac{5\left[(1 + j2\omega)e^{-j2\omega} - 1\right]}{\omega^{2}}$');
end

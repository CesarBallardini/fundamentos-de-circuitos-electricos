function problema_18_2()
  % Problema 18.2 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): pulso triangular rectángulo.
  % Pulso triangular rectángulo: rampa de 0 a 1 entre t = 0 y t = 1, que cae a cero en t = 1.
  % Planteo: Integración por partes de t·e^(−jωt) entre 0 y 1.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('F(ω) = %s\n', '$\dfrac{(1 + j\omega)e^{-j\omega} - 1}{\omega^{2}}$');
end

function problema_18_37()
  % Problema 18.37 (Alexander y Sadiku, 3.ª ed., sección 18.4): función de transferencia de un divisor de corriente.
  % Fuente de corriente sobre 2 Ω, 1 H y 4 Ω en paralelo; io es la corriente del resistor de 4 Ω.
  % Planteo: Divisor de corriente: Io = Is·(1/4)/(1/2 + 1/jω + 1/4).
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('Io/Is = %s\n', '$\dfrac{j\omega}{4 + j3\omega}$');
end

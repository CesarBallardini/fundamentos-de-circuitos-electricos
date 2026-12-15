function problema_10_59()
  % Problema 10.59 (Alexander y Sadiku, 3.ª ed., sección 10.6): impedancia de salida con una fuente controlada.
  % Fuente de prueba de 1 A en la salida.
  I_prueba = 1;                               % entra por la salida
  Vo = -I_prueba * (-2i);                     % la corriente va de B hacia A por -j2 Ω
  VA = 40i * (I_prueba + 0.2*Vo);             % LCK en A
  Zsal = (VA - Vo + 10*I_prueba) / I_prueba;
  printf('Zsal = %.6g%+.6gi Ω\n', partes(Zsal));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end

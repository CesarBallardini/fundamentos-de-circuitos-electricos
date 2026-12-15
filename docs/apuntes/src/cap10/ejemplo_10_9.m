function ejemplo_10_9()
  % Ejemplo 10.9 (Alexander y Sadiku, 3.ª ed., sección 10.6, pp. 428–429): Thevenin con una fuente dependiente.
  % LCK y LTK a circuito abierto (Vth) y con una fuente de prueba de 3 A (Zth); IN = Vth/Zth.
  % Respuesta del libro: Vth = −j55 V, Zth = 4 − j0.667 Ω, IN = 13.56∠−80.54° A.
  Io = 15 / 1.5;                              % LCK en T a circuito abierto: 15 = Io + 0.5 Io
  Vth = Io*(2 - 4i) - 0.5*Io*(4 + 3i);
  Is = 3;                                     % fuente de prueba, como en el libro
  Io = Is / 1.5;                              % LCK con la fuente independiente abierta
  Zth = Io*(2 - 4i + 4 + 3i) / Is;
  printf('Vth = %.6g%+.6gj V\n', partes(Vth));
  printf('Zth = %.6g%+.6gj Ω\n', partes(Zth));
  printf('IN = %.6g%+.6gj A\n', partes(Vth / Zth));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end

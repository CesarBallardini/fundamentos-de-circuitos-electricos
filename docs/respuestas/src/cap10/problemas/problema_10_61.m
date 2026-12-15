function problema_10_61()
  % Problema 10.61 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin con una fuente controlada por corriente.
  % LCK en A a circuito abierto (Vth) y con 1 A de prueba (Zth).
  Ix = 2 / (1 - 1.5);                         % a circuito abierto
  Vth = -3i*Ix + 4*1.5*Ix;                    % VA más la caída en los 4 Ω (la corriente va de a hacia A)
  Ix = 1 / (1 - 1.5);                         % con 1 A de prueba en a
  Zth = -3i*Ix + 4*Ix;
  printf('Zth = %.6g%+.6gi Ω\n', partes(Zth));
  printf('Vth = %.6g%+.6gi V\n', partes(Vth));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end

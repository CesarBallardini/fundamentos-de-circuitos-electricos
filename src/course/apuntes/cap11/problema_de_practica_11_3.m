function problema_de_practica_11_3()
  % Problema de práctica 11.3 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 462): fuente, resistor e inductor.
  % I = V/(3 + j1); PR = ½|I|²R, PL = 0, la fuente entrega ½Re(V I*).
  % Respuesta del libro: 9.6 W (resistor), 0 W (inductor), 9.6 W (fuente).
  V = 8 * exp(1i * deg2rad(45));   % V, pico
  R = 3; ZL = 1i;                  % Ω
  I = V / (R + ZL);
  Sf = V * conj(I) / 2;
  SR = abs(I)^2 * R / 2;
  SL = abs(I)^2 * ZL / 2;
  printf('|I| = %.6g A\n', abs(I));
  printf('∠I = %.6g °\n', rad2deg(angle(I)));
  printf('P 3 Ω = %.6g W\n', SR);
  printf('P inductor = %.6g W\n', real(SL));
  printf('P fuente, entregada = %.6g W\n', real(Sf));
  printf('S fuente, entregada = %.6g%+.6gj VA\n', partes(Sf));
  printf('S resistor más inductor = %.6g%+.6gj VA\n', partes(SR + SL));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end

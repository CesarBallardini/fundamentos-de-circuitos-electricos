function problema_de_practica_11_4()
  % Problema de práctica 11.4 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 464): la potencia de cada elemento.
  % Figura 11.6: nodo a entre 8 Ω, −j2 Ω y j4 Ω; S absorbida = ½VI* con la convención pasiva.
  % Respuesta del libro: fuente de 40 V, −60 W; fuente de j20 V, −40 W; resistor, 100 W; los demás, 0 W.
  V1 = 40; V2 = 20i;            % V, pico
  R = 8; ZC = -2i; ZL = 4i;     % Ω
  Va = (V1/R + V2/ZL) / (1/R + 1/ZC + 1/ZL);
  IR = (V1 - Va) / R;
  IL = (Va - V2) / ZL;
  IC = Va / ZC;
  S40 = -V1 * conj(IR) / 2;
  S20 = V2 * conj(IL) / 2;
  SR = abs(IR)^2 * R / 2;
  SL = abs(IL)^2 * ZL / 2;
  SC = abs(IC)^2 * ZC / 2;
  printf('Va = %.6g%+.6gj V\n', partes(Va));
  printf('P fuente de 40 V = %.6g W\n', real(S40));
  printf('P fuente de j20 V = %.6g W\n', real(S20));
  printf('P 8 Ω = %.6g W\n', real(SR));
  printf('P inductor = %.6g W\n', partes(SL)(1));
  printf('P capacitor = %.6g W\n', partes(SC)(1));
  printf('Q fuente de 40 V = %.6g VAR\n', imag(S40));
  printf('Q fuente de j20 V = %.6g VAR\n', imag(S20));
  printf('suma de potencias complejas absorbidas = %.6g%+.6gj VA\n', partes(S40 + S20 + SR + SL + SC));
end

function x = partes(z)
  % Parte real e imaginaria del fasor z, sin el ruido de redondeo (ni -0), para imprimirlo en forma rectangular.
  x = round([real(z), imag(z)] * 1e9) / 1e9 + 0;
end

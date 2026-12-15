function ejemplo_5_12()
  % Ejemplo 5.12 (Alexander y Sadiku, 3.ª ed., sección 5.10, pp. 196–197): convertidor digital-analógico de cuatro bits.
  % -Vo = V1 + 0.5 V2 + 0.25 V3 + 0.125 V4 (5.23). Libro: de 0 a 1.875 V en pasos de 0.125 V (tabla 5.2).
  Rf = 10e3;
  R = [10e3 20e3 40e3 80e3];   % R1 (bit más significativo) a R4 (menos significativo)
  for N = 0:15
    bits = dec2bin(N, 4);       % [V1 V2 V3 V4], cada bit de 0 o 1 V
    V = bits - '0';
    printf('−Vo (%s) = %.6g V\n', bits, sum(Rf ./ R .* V));
  end
end

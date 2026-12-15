function problema_5_83()
  % Problema 5.83 (Alexander y Sadiku, 3.ª ed., sección 5.10): diseño de un CDA de seis bits.
  % -Vo = V1 + V2/2 + V3/4 + V4/8 + V5/16 + V6/32; se recorren las 64 palabras para a).
  Rf = 10e3;
  R = 10e3 * 2.^(0:5);   % R1 (bit más significativo) a R6
  cda = @(bits) sum(Rf ./ R .* (bits - '0'));   % −Vo [V] de la palabra 'V1…V6'
  for N = 0:63
    palabra = dec2bin(N, 6);
    if abs(cda(palabra) - 1.1875) < 1e-12
      break
    end
  end
  printf('diseño = %s\n', 'sumador inversor con Rf = 10 kΩ y entradas de 10, 20, 40, 80, 160 y 320 kΩ; bits de 0 o 1 V');
  printf('a) palabra V1…V6 = %s\n', palabra);
  printf('b) −Vo = %.6g V\n', cda('011011'));
  printf('c) −Vo máx = %.6g V\n', cda('111111'));
end

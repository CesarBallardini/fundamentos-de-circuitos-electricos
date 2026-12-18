function ejemplo_12_13()
  % Ejemplo 12.13 (Alexander y Sadiku, 3.ª ed., sección 12.10, pp. 537–538): tres wattímetros en la carga del 12.9.
  % Cada wattímetro lee Re(V conj(I)) de su fase; PT = suma = sum |I|^2 R.
  % Respuesta del libro: P1 = 667 W, P2 = 800 W, P3 = 600 W; PT = 2067 W, igual a Σ|I|²R.
  v = fasor(100, [0 120 -120]);               % VAN, VBN, VCN (acb)
  z = [15, 10 + 5j, 6 - 8j];
  il = v ./ z;
  w = real(v .* conj(il));
  printf('W1 = %.6g W\n', w(1));
  printf('W2 = %.6g W\n', w(2));
  printf('W3 = %.6g W\n', w(3));
  printf('PT = %.6g W\n', sum(w));
  printf('PT por resistores = %.6g W\n', sum(abs(il).^2 .* real(z)));
end

function z = fasor(modulo, angulo_grados)
  % El fasor de módulo y ángulo (en grados) dados; con un vector de ángulos, un fasor por ángulo.
  z = modulo * exp(1j * angulo_grados * pi / 180);
end

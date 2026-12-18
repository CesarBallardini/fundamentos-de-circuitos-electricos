function ejemplo_14_10()
  % Ejemplo 14.10 (Alexander y Sadiku, 3.ª ed., sección 14.7, pp. 640–641): un pasabajas pasivo de segundo orden.
  % H(s) = R/(s²RLC + sL + R), con R = 2 kΩ, L = 2 H y C = 2 µF (figura 14.39); |H|² = 1/2 en ωc.
  % Respuesta del libro: H(0) = 1, H(∞) = 0 y ωc = 742 rad/s.
  R = 2e3;
  L = 2;
  C = 2e-6;
  num = R;
  den = [R * L * C, L, R];   % H(s) = R/(s²RLC + sL + R)
  a = (L * C)^2;
  b = (L / R)^2 - 2 * L * C;
  x = (-b + sqrt(b^2 + 4 * a)) / (2 * a);   % la raíz positiva de a x² + b x − 1 = 0
  H_inf = 0;
  if numel(num) == numel(den)
    H_inf = num(1) / den(1);
  end
  printf('H(0) = %.6g\n', num(end) / den(end));
  printf('H(∞) = %.6g\n', H_inf);
  printf('ωc = %.6g rad/s\n', sqrt(x));
end

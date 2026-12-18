function ejemplo_18_2()
  % Ejemplo 18.2 (Alexander y Sadiku, 3.ª ed., sección 18.2, p. 815): transformada de un pulso rectangular.
  % Figura 18.4: pulso de altura A y ancho τ centrado en el origen; F(ω) = Aτ senc(ωτ/2).
  % Se integra la definición: el pulso es par, así que F = ∫ A cos ωt dt entre −τ/2 y τ/2.
  % Respuesta del libro: F(ω) = 20 senc ω con A = 10 y τ = 2.
  A = 10; tau = 2;   % V, s
  F = @(w) integral(@(t) A * cos(w * t), -tau / 2, tau / 2, 'AbsTol', 1e-12, 'RelTol', 1e-10);
  cero = fzero(F, [2 4], optimset('TolX', 1e-14));
  printf('F(ω) = %s\n', 'Aτ senc(ωτ/2) = 20 senc ω');
  printf('F(0) = %.6g\n', F(0));
  printf('F(1) = %.6g\n', F(1));
  printf('primer cero = %.6g rad/s\n', cero);
end

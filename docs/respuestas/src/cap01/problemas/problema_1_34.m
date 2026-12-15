function problema_1_34()
  % Problema 1.34 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía diaria y potencia media.
  % Figura 1.32: W = Σ P Δt sobre los escalones; P media = W/24 h.
  quiebres = [0, 6, 8, 18, 22, 24];             % h
  potencias = [200, 800, 200, 1200, 200];       % W en cada escalón
  W = sum(potencias .* diff(quiebres)) / 1000;  % kWh
  printf('a) W = %.6g kWh\n', W);
  printf('b) P media = %.6g W\n', W * 1000 / 24);
end

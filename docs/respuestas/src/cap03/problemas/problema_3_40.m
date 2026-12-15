function problema_3_40()
  % Problema 3.40 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): un puente equilibrado por lazos.
  % LTK en los tres lazos; io = i1 (figura 3.86).
  A = [2e3 + 6e3 + 4e3, -6e3,            -4e3;               % lazo 1
       -6e3,            6e3 + 6e3 + 2e3, -2e3;               % lazo 2
       -4e3,            -2e3,            2e3 + 4e3 + 4e3];   % lazo 3
  b = [30; 0; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('io = %.6g mA\n', i1*1e3);
end

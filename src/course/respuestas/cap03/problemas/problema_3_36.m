function problema_3_36()
  % Problema 3.36 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.6 por lazos.
  % LTK en los dos lazos de la figura 3.55.
  A = [4 + 6, -6;       % lazo 1
       -6,    6 + 2];   % lazo 2: la fuente de 10 V se recorre de + a −
  b = [12; -10];
  x = A \ b;
  i1 = x(1); i2 = x(2);
  printf('vo = %.6g V\n', 6*(i1 - i2));
  printf('I1 = %.6g A\n', -i1);
  printf('I2 = %.6g A\n', i1 - i2);
  printf('I3 = %.6g A\n', i2);
end

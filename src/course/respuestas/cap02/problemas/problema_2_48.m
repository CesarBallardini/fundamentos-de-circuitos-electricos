function problema_2_48()
  % Problema 2.48 (Alexander y Sadiku, 3.ª ed., sección 2.7): de estrella a delta.
  % Ra = (R1 R2 + R2 R3 + R3 R1)/R1 y análogas (cada lado de la delta, opuesto a su brazo).
  suma = @(r) r(1) * r(2) + r(2) * r(3) + r(3) * r(1);
  a = [10 10 10];   % brazos de la estrella a)
  b = [30 20 50];   % brazos de la estrella b)
  printf('a) Ra (b–c) = %.6g Ω\n', suma(a) / a(1));
  printf('a) Rb (c–a) = %.6g Ω\n', suma(a) / a(2));
  printf('a) Rc (a–b) = %.6g Ω\n', suma(a) / a(3));
  printf('b) Ra (b–c) = %.6g Ω\n', suma(b) / b(1));
  printf('b) Rb (c–a) = %.6g Ω\n', suma(b) / b(2));
  printf('b) Rc (a–b) = %.6g Ω\n', suma(b) / b(3));
end

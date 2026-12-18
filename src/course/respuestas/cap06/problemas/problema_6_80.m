function problema_6_80()
  % Problema 6.80 (Alexander y Sadiku, 3.ª ed., sección 6.6): la ecuación que resuelve una computadora analógica.
  % Figura 6.93: pesos Rf/R del sumador: vo'' = -2 vo - 5 vo' + f.
  Rf = 1e6;                         % Ohm
  b = Rf / 200e3; c = Rf / 500e3;   % pesos de vo' y de vo
  printf('ecuación = %s\n', sprintf('$\\dfrac{d^2v_o}{dt^2}+%g\\dfrac{dv_o}{dt}+%gv_o=f(t)$', b, c));
end

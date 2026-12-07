function varargout = ejemplo_2_15()
  % Ejemplo 2.15 (Alexander y Sadiku, 3.a ed., seccion 2.7): transformacion estrella-delta (figura 2.52).
  % Planteo MNA de la red completa: incognitas [va; vc; vn; iV]; i = -iV, Rab = 120/i.
  % Respuesta del libro: Rab = 9.632 ohm, i = 12.458 A.
  A = [1/12.5 + 1/10 + 1/30, -1/12.5,             -1/10,             1;    % nodo a
       -1/12.5,               1/12.5 + 1/5 + 1/15, -1/5,              0;    % nodo c
       -1/10,                -1/5,                 1/10 + 1/5 + 1/20, 0;    % nodo n
       1,                     0,                   0,                 0];   % fuente: va = 120
  b = [0; 0; 0; 120];
  x = A \ b;
  va = x(1); vc = x(2); vn = x(3); iV = x(4);
  i = -iV;
  P = [(va - vc)^2/12.5, (va - vn)^2/10, (vc - vn)^2/5, vc^2/15, vn^2/20, va^2/30, va*iV];
  % Estrella en n -> delta, y luego serie y paralelo.
  par = @(r1, r2) r1*r2/(r1 + r2);
  s = 10*20 + 20*5 + 5*10;
  Rab_yd = par(par(12.5, s/20) + par(15, s/10), par(30, s/5));
  r = struct('A', A, 'b', b, 'i', i, 'Rab', 120/i, 'Rab_yd', Rab_yd, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('Rab = %.4f ohm (estrella-delta: %.4f ohm)\ni = %.4f A\n', r.Rab, Rab_yd, i);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = ejemplo_2_15();
%! assert(r.Rab, 9.632, 1e-3);
%! assert(r.i, 12.458, 2e-3);
%! assert(r.Rab_yd, r.Rab, 1e-12);
%! assert(r.sumaP, 0, 1e-9);

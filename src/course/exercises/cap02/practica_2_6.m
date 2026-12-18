function varargout = practica_2_6()
  % Problema de practica 2.6 (Alexander y Sadiku, 3.a ed., seccion 2.4): LTK con una fuente dependiente
  % (figura 2.24). Planteo por lazos: incognitas [i; vx]; despues vo = -5 i.
  % Respuesta del libro: vx = 10 V, vo = -5 V.
  A = [10 + 5, 2;    % lazo: -35 + 10 i + 2 vx + 5 i = 0
       -10,    1];   % control: vx = 10 i
  b = [35; 0];
  x = A \ b;
  i = x(1); vx = x(2);
  vo = -5*i;
  P = [10*i^2, 5*i^2, 35*(-i), 2*vx*i];
  r = struct('A', A, 'b', b, 'i', i, 'vx', vx, 'vo', vo, 'P', P, 'sumaP', sum(P));
  if nargout > 0
    varargout{1} = r;
  else
    printf('i = %.4f A\nvx = %.4f V\nvo = %.4f V\n', i, vx, vo);
    printf('Suma de potencias absorbidas: %.2e W\n', r.sumaP);
  end
end

%!test
%! r = practica_2_6();
%! assert(r.vx, 10, 1e-12);
%! assert(r.vo, -5, 1e-12);
%! assert(r.sumaP, 0, 1e-9);
